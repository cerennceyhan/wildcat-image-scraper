from pathlib import Path
from unittest.mock import MagicMock, patch

from wildcat_scraper import scraper
from wildcat_scraper.cli import build_parser, main


def test_build_search_url_contains_query_and_page():
    url = scraper.build_search_url("snow leopard", 3)
    assert url.startswith(scraper.SEARCH_URL)
    assert "phrase=snow+leopard" in url
    assert "page=3" in url


def test_every_species_has_phrase_and_folder():
    for key, (phrase, folder) in scraper.SPECIES.items():
        assert phrase and folder.endswith("_verisi"), key


def test_parser_defaults_match_original_script():
    args = build_parser().parse_args([])
    assert (args.species, args.start, args.end) == ("lynx", 1, 20)


def test_scrape_downloads_unique_images(tmp_path):
    def element(src):
        el = MagicMock()
        el.get_attribute.return_value = src
        return el

    driver = MagicMock()
    driver.find_elements.return_value = [element("http://x/a.jpg"), element("http://x/a.jpg"), element("http://x/b.jpg")]
    with patch.object(scraper, "download_image", side_effect=lambda u, d: d.write_bytes(b"x")), \
         patch.object(scraper.time, "sleep"):
        saved = scraper.scrape("lynx", tmp_path / "out", 1, 2, driver=driver)

    assert saved == 2  # duplicates and the repeated page are skipped
    assert len(list((tmp_path / "out").glob("*.jpg"))) == 2
    driver.quit.assert_not_called()  # caller owns an injected driver


def test_main_rejects_bad_page_range(capsys):
    try:
        main(["--start", "5", "--end", "2"])
    except SystemExit as exc:
        assert exc.code == 2
