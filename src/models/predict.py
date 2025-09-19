import os, joblib, numpy as np
from src.utils.logger import info
MODEL_PATH = 'models/model.pkl'

def load_model(path=MODEL_PATH):
    if not os.path.exists(path):
        raise FileNotFoundError(path)
    return joblib.load(path)

def predict_proba(model, X_df):
    try:
        preds = model.predict(X_df)
        return preds
    except Exception as e:
        info('Predict error: '+str(e))
        return np.zeros(len(X_df))
