import time, os
from src.utils.logger import info, error
from src.utils.config_loader import load_settings
cfg = load_settings('config/settings.yaml')
print('Starting LIVE loop')
from src.execution.mt5_connector import init_mt5, mt5_place_order
if not init_mt5():
    error('MT5 init failed'); raise SystemExit(1)
ens = None
while True:
    try:
        if not os.path.exists('data/features.parquet'):
            time.sleep(2); continue
        import pandas as pd
        df = pd.read_parquet('data/features.parquet')
        from src.strategies.ensemble import Ensemble
        ens = Ensemble()
        sig = ens.generate(df).iloc[-1]
        if sig == 1:
            res = mt5_place_order('buy', cfg.get('lot_size',0.01)); info('Live buy '+str(res))
        elif sig == -1:
            res = mt5_place_order('sell', cfg.get('lot_size',0.01)); info('Live sell '+str(res))
        else:
            info('No signal')
        time.sleep(5)
    except KeyboardInterrupt:
        break
    except Exception as e:
        error('Live loop error: '+str(e)); time.sleep(2)
