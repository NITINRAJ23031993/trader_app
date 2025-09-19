import os
try:
    import shap
    import matplotlib.pyplot as plt
except Exception:
    shap = None

def save_shap_summary(model, X_sample, out_dir='models/explain'):
    os.makedirs(out_dir, exist_ok=True)
    if shap is None:
        print('shap not installed')
        return
    explainer = shap.TreeExplainer(model)
    sv = explainer.shap_values(X_sample)
    shap.summary_plot(sv, X_sample, show=False)
    plt.savefig(os.path.join(out_dir, 'shap_summary.png'))
    plt.clf()
    print('Saved SHAP summary')
