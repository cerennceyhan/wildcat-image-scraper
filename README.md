# 🐆 iStock Wildlife Image Scraper

**[Türkçe](#türkçe) | [English](#english)**

> ⚠️ **Educational use only.** Images downloaded from iStock are protected by copyright and need a licence for commercial use. This repository contains no images.

## English

Downloads search-result images of wild cat species (tiger, leopard, puma, lynx, cheetah) from iStock using Selenium, one folder per species.

### Setup

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
```

Google Chrome must be installed (the matching driver is downloaded automatically).

### Usage

```bash
python -m wildcat_scraper --species lynx                  # defaults: pages 1-20
python -m wildcat_scraper --species puma --start 1 --end 5
python -m wildcat_scraper --query "snow leopard" --folder snow_leopard_verisi
python -m wildcat_scraper --help
```

Images are saved to `kedigiller_verisi/<species_folder>/` (git-ignored).

| Option | Default | Description |
|---|---|---|
| `--species` | `lynx` | `tiger`, `leopard`, `puma`, `lynx`, `cheetah` |
| `--query` | species phrase | custom search phrase |
| `--folder` | species folder | output sub-folder name |
| `--output-dir` | `kedigiller_verisi` | base output directory |
| `--start` / `--end` | `1` / `20` | page range |
| `--delay` | `1` | seconds between pages |
| `--show-browser` | off | run Chrome with a visible window |

### Project layout

```
wildcat_scraper/
├── cli.py        # argument parsing and entry point
├── scraper.py    # Selenium + download logic
└── __main__.py   # enables `python -m wildcat_scraper`
tests/            # pytest suite (no network or browser needed)
```

### Tests

```bash
pip install -r requirements-dev.txt
pytest
```

---

## Türkçe

Selenium kullanarak iStock arama sonuçlarından vahşi kedi türlerinin (kaplan, leopar, puma, vaşak, çita) görsellerini tür başına ayrı klasöre indirir.

### Kurulum

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
```

Google Chrome yüklü olmalıdır (sürücü otomatik indirilir).

### Kullanım

```bash
python -m wildcat_scraper --species lynx                  # varsayılan: 1-20. sayfalar
python -m wildcat_scraper --species puma --start 1 --end 5
python -m wildcat_scraper --query "snow leopard" --folder snow_leopard_verisi
python -m wildcat_scraper --help
```

Görseller `kedigiller_verisi/<tür_klasörü>/` altına kaydedilir (`.gitignore`'dadır). Seçeneklerin açıklaması yukarıdaki tablodadır.

### Testler

```bash
pip install -r requirements-dev.txt
pytest
```
