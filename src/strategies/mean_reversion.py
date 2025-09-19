from src.strategies.base_strategy import StrategyBase
class MeanReversion(StrategyBase):
    def __init__(self, lookback=20, z_thresh=1.5):
        super().__init__('mean_reversion')
        self.lookback = lookback; self.z_thresh = z_thresh
    def generate_signals(self, df):
        m = df['Close'].rolling(self.lookback).mean()
        s = df['Close'].rolling(self.lookback).std()
        z = (df['Close'] - m) / (s + 1e-9)
        sig = (z < -self.z_thresh).astype(int) - (z > self.z_thresh).astype(int)
        return sig.fillna(0)
