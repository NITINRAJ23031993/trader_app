class StrategyBase:
    def __init__(self, name='base'):
        self.name = name
    def generate_signals(self, df):
        raise NotImplementedError()
