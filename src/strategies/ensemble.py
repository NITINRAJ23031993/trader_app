from src.strategies.mean_reversion import MeanReversion
from src.strategies.trend_following import TrendFollowing
class Ensemble:
    def __init__(self):
        self.mr = MeanReversion(); self.tf = TrendFollowing()
    def generate(self, df):
        s1 = self.mr.generate_signals(df)
        s2 = self.tf.generate_signals(df)
        votes = s1 + s2
        sig = votes.apply(lambda x: 1 if x>0 else (-1 if x<0 else 0))
        return sig.astype(int)
