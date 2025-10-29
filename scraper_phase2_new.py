#!/usr/bin/env python3
"""
Lark API Reference Documentation Scraper - Phase 2 for New URLs Only
Reads url_list_new.json and scrapes only new pages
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
    """Run Phase 2 only: scrape new pages from url_list_new.json"""
    logger.info("Starting Lark API documentation scraper - Phase 2 for New URLs Only")

    # Load new URL list
    url_list_path = Path('url_list_new.json')
    if not url_list_path.exists():
        logger.error("url_list_new.json not found! Run Phase 1 resume first.")
        return

    with open(url_list_path, 'r', encoding='utf-8') as f:
        new_urls = json.load(f)

    logger.info(f"Loaded {len(new_urls)} new URLs from url_list_new.json")

    if len(new_urls) == 0:
        logger.info("No new URLs to scrape!")
        return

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
            logger.info("Phase 2: Scraping new pages only")
            logger.info("=" * 60)

            for i, url_config in enumerate(new_urls, 1):
                logger.info(f"Progress: {i}/{len(new_urls)}")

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
            logger.info("Scraping of new URLs completed!")
            logger.info("=" * 60)

        finally:
            browser.close()


if __name__ == '__main__':
    main()
