import json, os

def write_summary(stats, out='backtest_outputs/summary.json'):
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out,'w') as f:
        json.dump(stats, f, indent=2)
    print('Wrote summary to', out)
