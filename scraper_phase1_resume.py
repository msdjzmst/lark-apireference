#!/usr/bin/env python3
"""
Lark API Reference Documentation Scraper - Phase 1 Resume
Continues URL collection from where it left off, avoiding duplicates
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
    """Run Phase 1 only: collect URLs, avoiding duplicates"""
    logger.info("Starting Lark API documentation scraper - Phase 1 Resume")

    # Initialize scraper
    scraper = LarkScraper('config.yaml')

    # Load existing URLs to avoid duplicates
    url_list_path = Path('url_list.json')
    existing_urls = []
    if url_list_path.exists():
        with open(url_list_path, 'r', encoding='utf-8') as f:
            existing_urls = json.load(f)

        # Add existing URLs to visited set
        for url_data in existing_urls:
            scraper.visited_urls.add(url_data['url'])

        logger.info(f"Loaded {len(existing_urls)} existing URLs to avoid duplicates")

    from playwright.sync_api import sync_playwright

    with sync_playwright() as p:
        # Launch browser
        browser = p.chromium.launch(
            headless=scraper.config['settings']['headless']
        )
        page = browser.new_page()

        try:
            logger.info("=" * 60)
            logger.info("Phase 1: Collecting URLs (Resume Mode)")
            logger.info("=" * 60)

            all_new_urls = []
            for base_url_config in scraper.config['base_urls']:
                url = base_url_config['url']
                section = base_url_config['section']

                urls = scraper.collect_urls(url, section, page)
                all_new_urls.extend(urls)

                # Add the base URL itself if not visited
                normalized_base = scraper._normalize_url(url)
                if normalized_base not in scraper.visited_urls:
                    all_new_urls.append({
                        'url': normalized_base,
                        'section': section
                    })
                    scraper.visited_urls.add(normalized_base)

                time.sleep(scraper.config['settings']['request_delay'])

            logger.info(f"Collected {len(all_new_urls)} new URLs")
            logger.info(f"Total URLs (existing + new): {len(existing_urls) + len(all_new_urls)}")

            # Merge with existing URLs
            all_urls = existing_urls + all_new_urls

            # Save updated URL list
            with open(url_list_path, 'w', encoding='utf-8') as f:
                json.dump(all_urls, f, indent=2, ensure_ascii=False)
            logger.info(f"Saved updated URL list to {url_list_path}")

            # Save new URLs separately for Phase 2
            if all_new_urls:
                new_urls_path = Path('url_list_new.json')
                with open(new_urls_path, 'w', encoding='utf-8') as f:
                    json.dump(all_new_urls, f, indent=2, ensure_ascii=False)
                logger.info(f"Saved {len(all_new_urls)} new URLs to {new_urls_path}")

            logger.info("=" * 60)
            logger.info("URL collection completed!")
            logger.info("=" * 60)

        finally:
            browser.close()


if __name__ == '__main__':
    main()
