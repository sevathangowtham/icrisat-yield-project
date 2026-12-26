import pandas as pd

from src.data import load_config, load_raw, build_rice_table, split_by_year
from src.evaluate import rmse, mae


def global_mean(train, val, config):
    target = config["target_column"]
    return pd.Series(train[target].mean(), index=val.index)


def district_mean(train, val, config):
    target = config["target_column"]
    district = config["district_column"]
    means = train.groupby(district)[target].mean()
    predicted = val[district].map(means)
    return predicted.fillna(train[target].mean())

def last_year(train, val, config):
    target = config["target_column"]
    district = config["district_column"]
    year = config["year_column"]

    known = pd.concat([train, val]).set_index([district, year])[target]

    keys = pd.MultiIndex.from_arrays([val[district], val[year] - 1])

    previous = pd.Series(known.reindex(keys).values, index=val.index)

    return previous.fillna(district_mean(train, val, config))


if __name__ == "__main__":
    config = load_config()
    train, val, _ = split_by_year(build_rice_table(load_raw(), config), config)
    actual = val[config["target_column"]]
    models = [("global mean", global_mean), ("district mean", district_mean), ("last year", last_year)]
    for name, model in models:
        predicted = model(train, val, config)
        print(f"{name:15s} RMSE {rmse(actual, predicted):8.1f}   MAE {mae(actual, predicted):8.1f}")