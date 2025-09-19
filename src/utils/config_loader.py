import yaml, os
def load_settings(path='config/settings.yaml'):
    if not os.path.exists(path):
        raise FileNotFoundError(path)
    with open(path) as f:
        return yaml.safe_load(f)
