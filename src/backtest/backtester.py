import os, pandas as pd
from src.strategies.ensemble import Ensemble
from src.backtest.metrics import compute_metrics
from src.utils.logger import info
if not os.path.exists('data/features.parquet'):
    raise SystemExit('No features found')
df = pd.read_parquet('data/features.parquet')
ens = Ensemble()
signals = ens.generate(df)
price = df['Close']
positions = signals.shift(1).fillna(0)
returns = price.pct_change().fillna(0)
strategy_returns = positions * returns
cumulative = (1 + strategy_returns).cumprod() * 10000
os.makedirs('backtest_outputs', exist_ok=True)
cumulative.to_csv('backtest_outputs/equity.csv')
metrics = compute_metrics(strategy_returns)
info(f"Backtest metrics: {metrics}")
import json
with open('backtest_outputs/stats.json','w') as f:
    json.dump(metrics, f, indent=2)
print('Backtest finished')
