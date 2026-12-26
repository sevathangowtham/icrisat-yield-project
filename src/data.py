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

def split_by_year(df, config):
    year = df[config["year_column"]]

    train = df[year <= config["train_end_year"]].copy()

    val = df[(year > config["train_end_year"]) & (year <= config["val_end_year"])].copy()

    test = df[year > config["val_end_year"]].copy()

    return train, val, test