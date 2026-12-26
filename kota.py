import os
import json
import datetime
import requests
from bs4 import BeautifulSoup
import gspread
from oauth2client.service_account import ServiceAccountCredentials

# --- KONFIGURASI ---
# Mengambil Key dari GitHub Secrets (nanti disetting)
SHEET_NAME = "SmartCity_Data"
CITY = "Jakarta"
API_KEY = os.environ["OPENWEATHER_API_KEY"] # Ambil dari Environment Variable

def run_etl():
    print("--- 1. Mulai Extract API ---")
    try:
        url = f"http://api.openweathermap.org/data/2.5/weather?q={CITY}&appid={API_KEY}&units=metric"
        res = requests.get(url).json()
        suhu = res['main']['temp']
        kelembapan = res['main']['humidity']
        kondisi = res['weather'][0]['description']
    except Exception as e:
        print(f"Error API: {e}")
        return

    print("--- 2. Mulai Extract Scraping ---")
    try:
        # Contoh scraping sederhana dari situs berita
        url_news = "https://news.google.com/search?q=Jakarta&hl=id-ID&gl=ID&ceid=ID:id"
        page = requests.get(url_news)
        soup = BeautifulSoup(page.content, "html.parser")
        headline = soup.find('a', class_='JtKRv').text 
    except:
        headline = "Tidak ada berita"

    print("--- 3. Transform & Load ke Google Sheets ---")
    # Setup Koneksi ke Sheets
    scope = ['https://spreadsheets.google.com/feeds', 'https://www.googleapis.com/auth/drive']
    
    # Membaca kredensial dari file yang akan dibuat oleh GitHub Actions
    creds = ServiceAccountCredentials.from_json_keyfile_name('credentials.json', scope)
    client = gspread.authorize(creds)
    
    # Buka Sheet dan pilih Worksheet pertama
    sheet = client.open(SHEET_NAME).sheet1
    
    # Siapkan Data
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    status = "Panas" if suhu > 27 else "Nyaman"
    
    row = [timestamp, CITY, suhu, kelembapan, kondisi, headline, status]
    
    # Simpan (Append)
    sheet.append_row(row)
    print("Sukses! Data tersimpan di Google Sheets.")

if __name__ == "__main__":
    run_etl()