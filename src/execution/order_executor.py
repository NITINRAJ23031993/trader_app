import json, os
from src.utils.logger import info, error
cfg = json.load(open('config/settings.yaml'))

def execute_order(side, volume, mode='paper'):
    info(f'Execute order: side={side} volume={volume} mode={mode}')
    if mode == 'paper':
        from datetime import datetime
        return {'status':'filled','side':side,'volume':volume,'price':None,'time':str(datetime.utcnow())}
    elif mode == 'live':
        try:
            from src.execution.mt5_connector import mt5_place_order
            return mt5_place_order(side, volume)
        except Exception as e:
            error('Live execution failed: '+str(e))
            return {'status':'error','error':str(e)}
    else:
        raise ValueError('Unknown mode')
