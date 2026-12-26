import pandas as pd
import yaml


def load_config(path="config.yaml"):
    with open(path) as f:
        return yaml.safe_load(f)


def load_raw(config_path="config.yaml"):
    config = load_config(config_path)
    df = pd.read_excel(config["raw_data_path"])
    return df


def build_rice_table(df, config):
    area = df[config["area_column"]]
    target = df[config["target_column"]]
    keep = (area > config["min_rice_area"]) & (target > 0)
    return df[keep].copy()