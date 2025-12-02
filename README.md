# 🐆 iStock Wildlife Image Scraper

**[Türkçe](#turkish) | [English](#english)**

---


## Türkçe

iStock platformundan vahşi kedi türlerinin (kaplan, leopar, puma, vaşak, çita) görsellerini otomatik olarak indiren Python projesi.

### 📝 Proje Hakkında

Bu proje, Selenium kullanarak iStock'tan belirli hayvan türlerine ait görselleri otomatik olarak çeker ve kategorilere ayırarak kaydeder.

**⚠️ ÖNEMLİ UYARI:** Bu proje yalnızca eğitim amaçlıdır. İndirilen görseller iStock'un telif haklarına tabidir ve ticari kullanım için lisans gerektirir.

### 🚀 Kurulum ve Çalıştırma

#### 1. Gerekli Kütüphaneleri Yükleyin

```bash
pip install selenium requests webdriver-manager
```

#### 2. Chrome Tarayıcı Yüklü Olmalı

Proje Chrome WebDriver kullanır, Chrome tarayıcının yüklü olması gerekir.

#### 3. Uygulamayı Çalıştırın

```bash
python webscrapping.py
```

### 📁 Klasör Yapısı

```
veri_madenciligi_final/
├── webscrapping.py            # Ana scraping scripti
├── kedigiller_verisi/         # Ana veri klasörü
│   ├── kaplanlar_verisi/      # Kaplan görselleri (gitignore'da)
│   ├── leopar_verisi/         # Leopar görselleri (gitignore'da)
│   ├── puma_verisi/           # Puma görselleri (gitignore'da)
│   ├── vasak_verisi/          # Vaşak görselleri (gitignore'da)
│   └── cita_verisi/           # Çita görselleri (gitignore'da)
└── README.md
```

### ⚠️ Telif Hakları Notu

**Bu repository görselleri içermez!**

- İndirilen tüm görseller **iStock'un telif hakkına** tabidir
- Görseller `.gitignore` ile engellenmiştir
- Bu kod **yalnızca eğitim amaçlıdır**
- Ticari kullanım için iStock'tan lisans almanız gerekmektedir

### 🛠️ Nasıl Çalışır?

1. Selenium ile Chrome tarayıcı açılır (headless mode)
2. iStock'ta belirlenen hayvan türleri aranır
3. Her sayfa için görseller bulunur ve indirilir
4. Görseller türlerine göre `kedigiller_verisi/` klasörü altında ayrı klasörlere kaydedilir
5. Sayfa sayfa ilerleyerek belirlenen aralıktaki tüm görseller çekilir

---

## English

Python project that automatically downloads images of wild cat species (tiger, leopard, puma, lynx, cheetah) from iStock platform.

### 📝 About the Project

This project automatically scrapes images of specific animal species from iStock using Selenium and saves them categorized by species.

**⚠️ IMPORTANT WARNING:** This project is for educational purposes only. Downloaded images are subject to iStock's copyright and require licensing for commercial use.

### 🚀 Installation and Running

#### 1. Install Required Libraries

```bash
pip install selenium requests webdriver-manager
```

#### 2. Chrome Browser Must Be Installed

The project uses Chrome WebDriver, Chrome browser must be installed.

#### 3. Run the Application

```bash
python webscrapping.py
```

### 📁 Folder Structure

```
veri_madenciligi_final/
├── webscrapping.py            # Main scraping script
├── kedigiller_verisi/         # Main data folder
│   ├── kaplanlar_verisi/      # Tiger images (in gitignore)
│   ├── leopar_verisi/         # Leopard images (in gitignore)
│   ├── puma_verisi/           # Puma images (in gitignore)
│   ├── vasak_verisi/          # Lynx images (in gitignore)
│   └── cita_verisi/           # Cheetah images (in gitignore)
└── README.md
```

### ⚠️ Copyright Notice

**This repository does not contain images!**

- All downloaded images are **subject to iStock's copyright**
- Images are blocked by `.gitignore`
- This code is **for educational purposes only**
- You need to obtain a license from iStock for commercial use

### 🛠️ How It Works

1. Opens Chrome browser with Selenium (headless mode)
2. Searches for specified animal species on iStock
3. Finds and downloads images from each page
4. Saves images in separate folders under `kedigiller_verisi/` by species
5. Iterates through pages to collect all images in the specified range

