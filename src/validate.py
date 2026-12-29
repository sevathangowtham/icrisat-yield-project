import pandas as pd

from src.data import load_config, load_raw, build_rice_table, split_by_year
from src.features import add_lag_features, add_climate_anomalies, feature_columns, SEASON_PREFIXES
from src.evaluate import rmse, mae
from src.train import run


def fold_configs(config):
    length = config["fold_length"]
    return [
        {**config, "train_end_year": end, "val_end_year": end + length}
        for end in config["fold_ends"]
    ]


def rolling_scores(rice, config, feature_sets):
    rows = []
    for fold in fold_configs(config):
        data = add_climate_anomalies(rice, fold)
        train, val, _ = split_by_year(data, fold)
        target = fold["target_column"]
        label = f"{fold['train_end_year'] + 1}-{fold['val_end_year']}"

        for name, cols in feature_sets.items():
            predicted = run(train, val, cols, target)
            rows.append({
                "fold": label,
                "features": name,
                "rmse": rmse(val[target], predicted),
                "mae": mae(val[target], predicted)
            })

    return pd.DataFrame(rows)


if __name__ == "__main__":
    config = load_config()
    rice = add_lag_features(build_rice_table(load_raw(), config), config)

    all_cols = feature_columns(rice, config)
    climate = [c for c in all_cols if c.startswith(SEASON_PREFIXES)]
    no_climate = [c for c in all_cols if c not in climate]

    feature_sets = {
        "no climate": no_climate,
        "raw climate": all_cols,
        "anomalies": no_climate + [f"{c} anomaly" for c in climate],
    }

    scores = rolling_scores(rice, config, feature_sets)

    for metric in ("rmse", "mae"):
        table = scores.pivot(
            index="features",
            columns="fold",
            values=metric
        )
        table["mean"] = table.mean(axis=1)

        print(metric.upper())
        print(table.round(1), "\n")