from sklearn.ensemble import HistGradientBoostingRegressor

from src.data import load_config, load_raw, build_rice_table, split_by_year
from src.features import add_lag_features, feature_columns, SEASON_PREFIXES
from src.evaluate import rmse, mae


def run(train, val, cols, target):
    model = HistGradientBoostingRegressor(random_state=42)
    model.fit(train[cols], train[target])
    return model.predict(val[cols])


if __name__ == "__main__":
    config = load_config()
    rice = add_lag_features(build_rice_table(load_raw(), config), config)
    train, val, _ = split_by_year(rice, config)
    target = config["target_column"]

    all_cols = feature_columns(rice, config)
    climate = [c for c in all_cols if c.startswith(SEASON_PREFIXES)]
    lags = [c for c in all_cols if c.startswith("yield_")]

    experiments = {
        "all features": all_cols,
        "no climate": [c for c in all_cols if c not in climate],
        "no lags": [c for c in all_cols if c not in lags],
        "neither": [c for c in all_cols if c not in climate + lags],
    }
    for name, cols in experiments.items():
        predicted = run(train, val, cols, target)
        print(f"{name:14s} RMSE {rmse(val[target], predicted):8.1f}   MAE {mae(val[target], predicted):8.1f}")