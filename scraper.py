#!/usr/bin/env python3
"""
Lark API Reference Documentation Scraper
Scrapes Lark API documentation and converts it to Markdown format for Dify RAG
"""

import argparse
import json
import logging
import os
import re
import time
from pathlib import Path
from typing import Dict, List, Set
from urllib.parse import urljoin, urlparse

import html2text
import yaml
from bs4 import BeautifulSoup
from playwright.sync_api import sync_playwright, Page, TimeoutError as PlaywrightTimeout


# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class LarkScraper:
    """Scraper for Lark API documentation"""

    def __init__(self, config_path: str = "config.yaml"):
        """Initialize the scraper with configuration"""
        self.config = self._load_config(config_path)
        self.visited_urls: Set[str] = set()
        self.url_queue: List[Dict[str, str]] = []
        self.html_converter = html2text.HTML2Text()

        # Configure html2text
        self.html_converter.ignore_links = False
        self.html_converter.ignore_images = False
        self.html_converter.body_width = 0  # No wrapping
        self.html_converter.single_line_break = False

    def _load_config(self, config_path: str) -> dict:
        """Load configuration from YAML file"""
        with open(config_path, 'r', encoding='utf-8') as f:
            return yaml.safe_load(f)

    def _normalize_url(self, url: str) -> str:
        """Normalize URL by removing fragments and query params"""
        parsed = urlparse(url)
        return f"{parsed.scheme}://{parsed.netloc}{parsed.path}"

    def _get_filename_from_url(self, url: str, section: str) -> str:
        """Generate filename from URL path"""
        parsed = urlparse(url)
        path = parsed.path.strip('/')

        # Extract the last meaningful part of the path
        parts = path.split('/')
        if parts:
            filename = parts[-1]
        else:
            filename = "index"

        # Sanitize filename
        filename = re.sub(r'[^\w\-]', '-', filename)
        filename = re.sub(r'-+', '-', filename)
        filename = filename.strip('-')

        return f"{filename}.md"

    def _wait_for_content(self, page: Page) -> None:
        """Wait for main content to load"""
        try:
            # Wait for the main content area to appear
            page.wait_for_selector('article, main, [role="main"]',
                                   timeout=self.config['settings']['page_load_timeout'])
            # Additional wait for JavaScript rendering
            time.sleep(2)
        except PlaywrightTimeout:
            logger.warning("Timeout waiting for content, proceeding anyway")

    def _expand_sidebar(self, page: Page) -> None:
        """Expand all collapsible sections in sidebar"""
        try:
            # Find all collapsed buttons in sidebar and click them
            buttons = page.query_selector_all('button[aria-expanded="false"]')
            logger.info(f"Found {len(buttons)} collapsed sections")

            for button in buttons:
                try:
                    button.click()
                    time.sleep(0.5)  # Wait for expansion animation
                except Exception as e:
                    logger.debug(f"Could not click button: {e}")
        except Exception as e:
            logger.warning(f"Error expanding sidebar: {e}")

    def collect_urls(self, start_url: str, section: str, page: Page) -> List[Dict[str, str]]:
        """Collect all documentation URLs from the sidebar"""
        logger.info(f"Collecting URLs from {start_url}")

        try:
            page.goto(start_url, wait_until="networkidle")
            self._wait_for_content(page)
            self._expand_sidebar(page)

            # Get all links from the page (broader selector)
            # Try multiple approaches to find links
            links = []

            # Try getting all links with /document in href
            all_links = page.query_selector_all('a[href*="/document"]')
            links.extend(all_links)

            # Also try navigation-specific selectors
            nav_links = page.query_selector_all('nav a, aside a, [role="navigation"] a')
            links.extend(nav_links)

            logger.info(f"Found {len(links)} total links on page")

            urls = []
            for link in links:
                try:
                    href = link.get_attribute('href')
                    if not href:
                        continue

                    # Make absolute URL
                    absolute_url = urljoin(start_url, href)
                    normalized_url = self._normalize_url(absolute_url)

                    # Only include documentation URLs
                    if 'open.larksuite.com/document' in normalized_url:
                        if normalized_url not in self.visited_urls:
                            urls.append({
                                'url': normalized_url,
                                'section': section
                            })
                            self.visited_urls.add(normalized_url)

                except Exception as e:
                    logger.debug(f"Error processing link: {e}")

            logger.info(f"Collected {len(urls)} unique URLs from {section}")
            return urls

        except Exception as e:
            logger.error(f"Error collecting URLs from {start_url}: {e}")
            return []

    def _extract_main_content(self, page: Page) -> tuple:
        """Extract main content and metadata from page"""
        html_content = page.content()
        soup = BeautifulSoup(html_content, 'lxml')

        # Extract title
        title = "Untitled"
        title_elem = soup.find('h1')
        if title_elem:
            title = title_elem.get_text(strip=True)

        # Extract last updated date
        last_updated = ""
        date_elem = soup.find(string=re.compile(r'Last updated'))
        if date_elem:
            last_updated = date_elem.strip()

        # Extract main content
        # Try different selectors for main content
        main_content = None
        selectors = [
            'article',
            'main',
            '[role="main"]',
            '.content',
            '.document-content',
            '#content'
        ]

        for selector in selectors:
            main_content = soup.select_one(selector)
            if main_content:
                break

        # Always remove navigation elements, even if main_content was found
        if main_content:
            # Remove unwanted elements more aggressively
            unwanted_selectors = [
                'nav', 'header', 'footer', 'aside',
                '[role="navigation"]', '[role="banner"]', '[role="complementary"]',
                '.navigation', '.sidebar', '.menu', '.left-sidebar', '.right-sidebar',
                '.breadcrumb', '.toc', '.table-of-contents',
                'button', 'input', 'form', 'select', 'textarea',
                # Lark-specific selectors
                '[class*="sidebar"]', '[class*="navigation"]', '[class*="menu"]',
                '[id*="sidebar"]', '[id*="navigation"]', '[id*="menu"]'
            ]
            for selector in unwanted_selectors:
                for elem in main_content.select(selector):
                    elem.decompose()

            # Remove lists that are primarily links (navigation lists)
            # Target ul/ol that have >80% of children as links
            for list_elem in main_content.find_all(['ul', 'ol']):
                links = list_elem.find_all('a')
                items = list_elem.find_all('li')
                if items and len(links) / len(items) > 0.8:
                    list_elem.decompose()

        if not main_content:
            # Fallback: use body but remove navigation elements
            main_content = soup.find('body')
            if main_content:
                # Remove navigation, header, footer and other UI elements
                unwanted_selectors = [
                    'nav', 'header', 'footer', 'aside',
                    '[role="navigation"]', '[role="banner"]', '[role="complementary"]',
                    '.navigation', '.sidebar', '.menu', '.left-sidebar', '.right-sidebar',
                    '.breadcrumb', '.toc', '.table-of-contents',
                    'button', 'input', 'form', 'select', 'textarea',
                    # Lark-specific selectors
                    '[class*="sidebar"]', '[class*="navigation"]', '[class*="menu"]',
                    '[id*="sidebar"]', '[id*="navigation"]', '[id*="menu"]'
                ]
                for selector in unwanted_selectors:
                    for elem in main_content.select(selector):
                        elem.decompose()

                # Remove lists that are primarily links (navigation lists)
                for list_elem in main_content.find_all(['ul', 'ol']):
                    links = list_elem.find_all('a')
                    items = list_elem.find_all('li')
                    if items and len(links) / len(items) > 0.8:
                        list_elem.decompose()

        return main_content, title, last_updated

    def scrape_page(self, url: str, section: str, page: Page) -> Dict[str, str]:
        """Scrape a single page and convert to markdown"""
        logger.info(f"Scraping {url}")

        try:
            page.goto(url, wait_until="networkidle")
            self._wait_for_content(page)

            # Extract content
            main_content, title, last_updated = self._extract_main_content(page)

            if not main_content:
                logger.warning(f"Could not find main content for {url}")
                return None

            # Convert to markdown
            content_html = str(main_content)
            markdown_content = self.html_converter.handle(content_html)

            # Create frontmatter
            frontmatter = f"""---
title: {title}
url: {url}
section: {section}
{f'last_updated: {last_updated}' if last_updated else ''}
---

"""

            full_markdown = frontmatter + markdown_content

            return {
                'url': url,
                'section': section,
                'title': title,
                'markdown': full_markdown
            }

        except Exception as e:
            logger.error(f"Error scraping {url}: {e}")
            return None

    def save_markdown(self, data: Dict[str, str]) -> None:
        """Save markdown content to file"""
        if not data:
            return

        section = data['section']
        url = data['url']
        markdown = data['markdown']

        # Create section directory
        output_dir = Path(self.config['settings']['output_dir']) / section
        output_dir.mkdir(parents=True, exist_ok=True)

        # Generate filename
        filename = self._get_filename_from_url(url, section)
        filepath = output_dir / filename

        # Check if file exists and skip_existing is enabled
        if filepath.exists() and self.config['settings']['skip_existing']:
            logger.info(f"Skipping existing file: {filepath}")
            return

        # Save markdown
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(markdown)

        logger.info(f"Saved: {filepath}")

    def run(self) -> None:
        """Run the scraper"""
        logger.info("Starting Lark API documentation scraper")

        with sync_playwright() as p:
            # Launch browser
            browser = p.chromium.launch(
                headless=self.config['settings']['headless']
            )
            page = browser.new_page()

            try:
                # Phase 1: Collect all URLs
                logger.info("=" * 60)
                logger.info("Phase 1: Collecting URLs")
                logger.info("=" * 60)

                all_urls = []
                for base_url_config in self.config['base_urls']:
                    url = base_url_config['url']
                    section = base_url_config['section']

                    urls = self.collect_urls(url, section, page)
                    all_urls.extend(urls)

                    # Add the base URL itself
                    normalized_base = self._normalize_url(url)
                    if normalized_base not in self.visited_urls:
                        all_urls.append({
                            'url': normalized_base,
                            'section': section
                        })
                        self.visited_urls.add(normalized_base)

                    time.sleep(self.config['settings']['request_delay'])

                logger.info(f"Total URLs to scrape: {len(all_urls)}")

                # Save URL list
                url_list_path = Path('url_list.json')
                with open(url_list_path, 'w', encoding='utf-8') as f:
                    json.dump(all_urls, f, indent=2, ensure_ascii=False)
                logger.info(f"Saved URL list to {url_list_path}")

                # Phase 2: Scrape all pages
                logger.info("=" * 60)
                logger.info("Phase 2: Scraping pages")
                logger.info("=" * 60)

                for i, url_config in enumerate(all_urls, 1):
                    logger.info(f"Progress: {i}/{len(all_urls)}")

                    url = url_config['url']
                    section = url_config['section']

                    # Scrape with retries
                    for attempt in range(self.config['settings']['max_retries']):
                        try:
                            data = self.scrape_page(url, section, page)
                            if data:
                                self.save_markdown(data)
                                break
                        except Exception as e:
                            if attempt < self.config['settings']['max_retries'] - 1:
                                logger.warning(f"Retry {attempt + 1} for {url}")
                                time.sleep(2)
                            else:
                                logger.error(f"Failed after {self.config['settings']['max_retries']} attempts: {url}")

                    # Rate limiting
                    time.sleep(self.config['settings']['request_delay'])

                logger.info("=" * 60)
                logger.info("Scraping completed!")
                logger.info("=" * 60)

            finally:
                browser.close()


def main():
    """Main entry point"""
    parser = argparse.ArgumentParser(
        description='Scrape Lark API documentation and convert to Markdown'
    )
    parser.add_argument(
        '--config',
        default='config.yaml',
        help='Path to configuration file (default: config.yaml)'
    )
    parser.add_argument(
        '--skip-existing',
        action='store_true',
        help='Skip existing markdown files'
    )
    parser.add_argument(
        '--headless',
        action='store_true',
        default=True,
        help='Run browser in headless mode (default: True)'
    )

    args = parser.parse_args()

    # Load config and override with command line args
    scraper = LarkScraper(args.config)
    if args.skip_existing:
        scraper.config['settings']['skip_existing'] = True
    if not args.headless:
        scraper.config['settings']['headless'] = False

    # Run scraper
    scraper.run()


if __name__ == '__main__':
    main()
