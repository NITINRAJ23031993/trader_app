#!/usr/bin/env python3
from src.utils.config_loader import load_settings
import subprocess
cfg = load_settings('config/settings.yaml')
print('Mode:', cfg['mode'])
subprocess.run(['python','src/ingest/data_fetcher.py'], check=False)
subprocess.run(['python','src/features/feature_engineering.py'], check=False)
subprocess.run(['python','src/models/train_ensemble.py'], check=False)
mode = cfg['mode'].lower()
if mode == 'backtest':
    subprocess.run(['python','src/backtest/backtester.py'], check=False)
elif mode == 'paper':
    subprocess.run(['python','src/execution/paper_loop.py'], check=False)
elif mode == 'live':
    subprocess.run(['python','src/execution/live_loop.py'], check=False)
else:
    print('Unknown mode in config')