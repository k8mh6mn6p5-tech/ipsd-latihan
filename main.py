import requests
import json
from google.cloud import bigquery
from datetime import datetime
import pytz

# Konfigurasi
PROJECT_ID = 'id-project-kamu-disini' # GANTI DENGAN PROJECT ID KAMU
DATASET_ID = 'crypto_data'
TABLE_ID = 'binance_prices'
SYMBOLS = ['BTCUSDT', 'ETHUSDT', 'BNBUSDT'] # Koin yang mau dilacak

def get_binance_data(symbol):
    """Mengambil harga terbaru dari Binance API"""
    url = f"https://api.binance.com/api/v3/ticker/price?symbol={symbol}"
    try:
        response = requests.get(url)
        data = response.json()
        return float(data['price'])
    except Exception as e:
        print(f"Error fetching {symbol}: {e}")
        return None

def stream_to_bigquery(request):
    """Fungsi utama yang akan dijalankan Cloud Function"""
    client = bigquery.Client()
    table_ref = client.dataset(DATASET_ID).table(TABLE_ID)
    
    rows_to_insert = []
    current_time = datetime.now(pytz.utc).isoformat()

    for symbol in SYMBOLS:
        price = get_binance_data(symbol)
        if price:
            rows_to_insert.append({
                "symbol": symbol,
                "price": price,
                "timestamp": current_time
            })
    
    # Insert ke BigQuery
    if rows_to_insert:
        errors = client.insert_rows_json(table_ref, rows_to_insert)
        if errors:
            return f"Error inserting rows: {errors}", 500
        return f"Success! Inserted {len(rows_to_insert)} rows.", 200
    else:
        return "No data fetched", 200