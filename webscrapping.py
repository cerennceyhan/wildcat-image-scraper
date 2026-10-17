import argparse
import os
import time
import requests
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

# WebDriver'ı başlat
options = webdriver.ChromeOptions()
options.add_argument("--headless")  # Tarayıcıyı arka planda çalıştırmak için
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

# Görselleri kaydetmek için klasör oluştur
# Her sınıf için klasör adı değişir (örn. "leopar_verisi"). Komut satırından verilebilir:
#   python webscrapping.py --folder leopar_verisi --query leopard --start 1 --end 20
parser = argparse.ArgumentParser(description="iStock görsel indirici")
parser.add_argument("--folder", default="vasak_verisi")
parser.add_argument("--query", default="lynx")
parser.add_argument("--start", type=int, default=1)
parser.add_argument("--end", type=int, default=20)
args = parser.parse_args()

folder_name = args.folder
if not os.path.exists(folder_name):
    os.mkdir(folder_name)

# İndirilecek sayfa aralığını belirtin
start_page = args.start
end_page = args.end

# Daha önce indirilen görsellerin URL'lerini tutan bir set
downloaded_images = set()

# Belirtilen sayfa aralığında gezerek görselleri indirme
for page in range(start_page, end_page + 1):
    url = f"https://www.istockphoto.com/tr/search/more-like-this/1447484922?assettype=image&phraseprocessing=excludenaturallanguage&phrase={args.query}&page={page}"
    print(f"Sayfa {page} işleniyor: {url}")

    # Sayfayı aç
    driver.get(url)
    time.sleep(5)  # Sayfanın yüklenmesi için bekle

    # Görsellerin bulunduğu öğeleri bul
    image_elements = driver.find_elements(By.XPATH, "//img[contains(@class, 'PnVbv5qRe5ya18jbe2Gt')]")

    # Görselleri indirme işlemi
    for idx, img in enumerate(image_elements):
        img_url = img.get_attribute("src")
        if img_url and img_url not in downloaded_images:  # Daha önce indirilmediyse
            try:
                # Görselleri kaydet
                img_name = os.path.join(folder_name, f"{args.query}_page{page}_{idx + 1}.jpg")
                img_data = requests.get(img_url).content
                with open(img_name, "wb") as file:
                    file.write(img_data)
                print(f"{img_name} indirildi.")
                downloaded_images.add(img_url)  # URL'yi kaydet
            except Exception as e:
                print(f"Görsel indirilemedi: {e}")
        time.sleep(1)  # İstekler arasında bekleme

print("Tüm görseller indirildi!")

# Tarayıcıyı kapat
driver.quit()
