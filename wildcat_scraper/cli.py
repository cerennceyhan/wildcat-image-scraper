import argparse
import logging
from pathlib import Path

from wildcat_scraper.scraper import SPECIES, scrape


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="wildcat_scraper",
        description="Download wild cat images from iStock search results (educational use only).",
    )
    parser.add_argument("--species", choices=sorted(SPECIES), default="lynx",
                        help="species to download (default: lynx)")
    parser.add_argument("--query", help="custom search phrase, overrides the species phrase")
    parser.add_argument("--folder", help="output sub-folder name (default depends on the species)")
    parser.add_argument("--output-dir", type=Path, default=Path("kedigiller_verisi"),
                        help="base output directory (default: kedigiller_verisi)")
    parser.add_argument("--start", type=int, default=1, help="first page (default: 1)")
    parser.add_argument("--end", type=int, default=20, help="last page (default: 20)")
    parser.add_argument("--delay", type=float, default=1.0, help="seconds between pages (default: 1)")
    parser.add_argument("--show-browser", action="store_true", help="run Chrome with a visible window")
    return parser


def main(argv=None) -> int:
    args = build_parser().parse_args(argv)
    if args.start < 1 or args.end < args.start:
        build_parser().error("--start must be >= 1 and --end must be >= --start")

    logging.basicConfig(level=logging.INFO, format="%(message)s")
    phrase, default_folder = SPECIES[args.species]
    query = args.query or phrase
    folder = args.folder or (default_folder if not args.query else args.query.replace(" ", "_"))

    saved = scrape(
        query=query,
        output_dir=args.output_dir / folder,
        start_page=args.start,
        end_page=args.end,
        delay=args.delay,
        headless=not args.show_browser,
    )
    print(f"Done. {saved} images saved to {args.output_dir / folder}")
    return 0
