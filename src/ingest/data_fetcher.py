import os, json, pandas as pd
import yfinance as yf
from src.utils.config_loader import load_settings
cfg = load_settings('config/settings.yaml')
symbol = cfg.get('symbol','XAUUSD')
yf_symbol = symbol if symbol!='XAUUSD' else 'GC=F'
start = cfg.get('start_date')
end = cfg.get('end_date') or None
print('Fetching', yf_symbol, 'from', start, 'to', end or 'now')
data = yf.download(yf_symbol, start=start, end=end, interval='1d', progress=False)
if data is None or data.empty:
    print('No data fetched.')
else:
    os.makedirs('data', exist_ok=True)
    data.to_csv('data/historical.csv')
    data.to_parquet('data/raw.parquet')
    print('Saved rows=', len(data))
