import requests
import os
from dotenv import load_dotenv

load_dotenv() #to load the .env file into os.environ

polygon_api_key = os.getenv("polygon_api_key")

ticker_limit = 1000
url = f"https://api.massive.com/v3/reference/dividends?apiKey={polygon_api_key}&limit={ticker_limit}"
response = requests.get(url)
data = response.json()
all_tickers = []
for ticker in data['results']:
    all_tickers.append(ticker)

while 'next_url' in data:
    response = requests.get(data['next_url'] + f"&apiKey={polygon_api_key}&limit={ticker_limit}")
    data = response.json()
    all_tickers.append(data)
    if 'error' in data:
        break
    for ticker in data['results']:
        all_tickers.append(ticker)
    
print(len(all_tickers))