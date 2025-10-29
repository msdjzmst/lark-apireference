#!/usr/bin/env python3
"""
Lark API Reference Documentation Scraper - Phase 2 Only
Reads url_list.json and scrapes all pages
"""

import json
import logging
import time
from pathlib import Path

from scraper import LarkScraper

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


def main():
    """Run Phase 2 only: scrape pages from url_list.json"""
    logger.info("Starting Lark API documentation scraper - Phase 2 Only")

    # Load URL list
    url_list_path = Path('url_list.json')
    if not url_list_path.exists():
        logger.error("url_list.json not found! Run the full scraper first.")
        return

    with open(url_list_path, 'r', encoding='utf-8') as f:
        all_urls = json.load(f)

    logger.info(f"Loaded {len(all_urls)} URLs from url_list.json")

    # Initialize scraper
    scraper = LarkScraper('config.yaml')

    from playwright.sync_api import sync_playwright

    with sync_playwright() as p:
        # Launch browser
        browser = p.chromium.launch(
            headless=scraper.config['settings']['headless']
        )
        page = browser.new_page()

        try:
            logger.info("=" * 60)
            logger.info("Phase 2: Scraping pages")
            logger.info("=" * 60)

            for i, url_config in enumerate(all_urls, 1):
                logger.info(f"Progress: {i}/{len(all_urls)}")

                url = url_config['url']
                section = url_config['section']

                # Scrape with retries
                for attempt in range(scraper.config['settings']['max_retries']):
                    try:
                        data = scraper.scrape_page(url, section, page)
                        if data:
                            scraper.save_markdown(data)
                            break
                    except Exception as e:
                        if attempt < scraper.config['settings']['max_retries'] - 1:
                            logger.warning(f"Retry {attempt + 1} for {url}: {e}")
                            time.sleep(2)
                        else:
                            logger.error(f"Failed after {scraper.config['settings']['max_retries']} attempts: {url}")

                # Rate limiting
                time.sleep(scraper.config['settings']['request_delay'])

            logger.info("=" * 60)
            logger.info("Scraping completed!")
            logger.info("=" * 60)

        finally:
            browser.close()


if __name__ == '__main__':
    main()
