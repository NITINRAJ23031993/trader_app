import os, pandas as pd
import pandas_ta as ta
from src.utils.config_loader import load_settings
cfg = load_settings('config/settings.yaml')
if os.path.exists('data/raw.parquet'):
    df = pd.read_parquet('data/raw.parquet')
elif os.path.exists('data/historical.csv'):
    df = pd.read_csv('data/historical.csv', index_col=0, parse_dates=True)
else:
    raise SystemExit('No data to build features')

df = df.sort_index()
df['ret_1'] = df['Close'].pct_change(1)
df['ret_5'] = df['Close'].pct_change(5)
df['atr_14'] = ta.atr(df['High'], df['Low'], df['Close'], length=14)
df['rsi_14'] = ta.rsi(df['Close'], length=14)
df['ema_8'] = df['Close'].ewm(span=8).mean()
df['ema_21'] = df['Close'].ewm(span=21).mean()
df['ema_55'] = df['Close'].ewm(span=55).mean()
bb = ta.bbands(df['Close'], length=20)
df['boll_w'] = (bb['BBU_20_2.0'] - bb['BBL_20_2.0']).abs()
df['vol_z'] = (df['atr_14'] - df['atr_14'].rolling(500).mean())/df['atr_14'].rolling(500).std()

df = df.dropna()

os.makedirs('data', exist_ok=True)
df.to_parquet('data/features.parquet')
print('Saved features rows=', len(df))
