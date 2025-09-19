import time, os
from src.strategies.ensemble import Ensemble
from src.execution.order_executor import execute_order
from src.utils.logger import info
print('Starting PAPER loop')
ens = Ensemble()
while True:
    try:
        if not os.path.exists('data/features.parquet'):
            time.sleep(2); continue
        import pandas as pd
        df = pd.read_parquet('data/features.parquet')
        sig = ens.generate(df).iloc[-1]
        if sig == 1:
            res = execute_order('buy', 0.01, mode='paper'); info('Paper buy '+str(res))
        elif sig == -1:
            res = execute_order('sell', 0.01, mode='paper'); info('Paper sell '+str(res))
        else:
            info('No signal')
        time.sleep(10)
    except KeyboardInterrupt:
        break
    except Exception as e:
        info('Paper loop error: '+str(e)); time.sleep(2)
