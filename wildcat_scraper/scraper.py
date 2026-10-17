"""Selenium based image downloader for iStock search results."""

import logging
import time
from pathlib import Path
from urllib.parse import urlencode

import requests

logger = logging.getLogger(__name__)

SEARCH_URL = "https://www.istockphoto.com/tr/search/more-like-this/1447484922"

# iStock uses obfuscated, generated CSS class names. If downloads suddenly return
# nothing, this is the first value to update.
IMAGE_XPATH = "//img[contains(@class, 'PnVbv5qRe5ya18jbe2Gt')]"

# species key -> (search phrase, output folder name)
SPECIES = {
    "tiger": ("tiger", "kaplanlar_verisi"),
    "leopard": ("leopard", "leopar_verisi"),
    "puma": ("puma", "puma_verisi"),
    "lynx": ("lynx", "vasak_verisi"),
    "cheetah": ("cheetah", "cita_verisi"),
}

REQUEST_TIMEOUT = 30


def build_search_url(query: str, page: int) -> str:
    """Return the iStock search URL for ``query`` at ``page``."""
    params = {
        "assettype": "image",
        "phraseprocessing": "excludenaturallanguage",
        "phrase": query,
        "page": page,
    }
    return f"{SEARCH_URL}?{urlencode(params)}"


def create_driver(headless: bool = True):
    """Create a Chrome WebDriver (driver binary is fetched automatically)."""
    from selenium import webdriver
    from selenium.webdriver.chrome.service import Service
    from webdriver_manager.chrome import ChromeDriverManager

    options = webdriver.ChromeOptions()
    if headless:
        options.add_argument("--headless")
    return webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)


def download_image(url: str, destination: Path) -> None:
    """Download ``url`` to ``destination``; raises on HTTP errors."""
    response = requests.get(url, timeout=REQUEST_TIMEOUT)
    response.raise_for_status()
    destination.write_bytes(response.content)


def scrape(
    query: str,
    output_dir: Path,
    start_page: int = 1,
    end_page: int = 20,
    delay: float = 1.0,
    page_load_wait: float = 5.0,
    headless: bool = True,
    driver=None,
) -> int:
    """Download every image found on pages ``start_page``..``end_page``.

    Returns the number of images saved. A ready-made ``driver`` can be passed in
    (used by the tests); otherwise one is created and closed here.
    """
    from selenium.webdriver.common.by import By

    output_dir.mkdir(parents=True, exist_ok=True)
    own_driver = driver is None
    driver = driver or create_driver(headless)

    seen = set()
    saved = 0
    try:
        for page in range(start_page, end_page + 1):
            url = build_search_url(query, page)
            logger.info("Processing page %d: %s", page, url)
            driver.get(url)
            time.sleep(page_load_wait)  # let the page render

            for idx, element in enumerate(driver.find_elements(By.XPATH, IMAGE_XPATH), 1):
                img_url = element.get_attribute("src")
                if not img_url or img_url in seen:
                    continue
                target = output_dir / f"{query}_page{page}_{idx}.jpg"
                try:
                    download_image(img_url, target)
                except requests.RequestException as exc:
                    logger.warning("Could not download %s: %s", img_url, exc)
                    continue
                seen.add(img_url)
                saved += 1
                logger.info("Saved %s", target)
            time.sleep(delay)  # be polite between requests
    finally:
        if own_driver:
            driver.quit()
    return saved
