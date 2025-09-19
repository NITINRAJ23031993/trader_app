import os, joblib
import pandas as pd
import lightgbm as lgb
from src.utils.logger import info
if not os.path.exists('data/features.parquet'):
    raise SystemExit('No features found')
df = pd.read_parquet('data/features.parquet')
features = ['ret_1','ret_5','atr_14','rsi_14','ema_8','ema_21','ema_55','boll_w','vol_z']
X = df[features].fillna(0)
y = (df['Close'].shift(-5)/df['Close'] - 1 > 0.001).astype(int)
X = X.iloc[:-5]; y = y.iloc[:-5]
dtrain = lgb.Dataset(X, label=y)
params = {'objective':'binary','metric':'auc','verbosity':-1,'num_leaves':31,'learning_rate':0.05}
bst = lgb.train(params, dtrain, num_boost_round=200)

os.makedirs('models', exist_ok=True)
joblib.dump(bst, 'models/model.pkl')
info('Saved model to models/model.pkl')
