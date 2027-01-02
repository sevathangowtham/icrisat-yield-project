import pandas as pd
from sklearn.ensemble import HistGradientBoostingRegressor, RandomForestRegressor
from sklearn.impute import SimpleImputer
from sklearn.linear_model import Ridge
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

from src.baselines import district_mean, last_year
from src.data import load_config, load_raw, build_rice_table, split_by_year
from src.evaluate import rmse, mae
from src.features import add_lag_features, add_climate_anomalies, feature_columns, SEASON_PREFIXES
from src.validate import fold_configs


def make_models():
    return {
        "ridge": make_pipeline(SimpleImputer(strategy="median"), StandardScaler(), Ridge(alpha=10.0)),
        "random forest": make_pipeline(
            SimpleImputer(strategy="median"),
            RandomForestRegressor(n_estimators=300, min_samples_leaf=3, n_jobs=-1, random_state=42),
        ),
        "gradient boosting": HistGradientBoostingRegressor(random_state=42),
    }


def compare(rice, config, feature_sets):
    rows = []
    for fold in fold_configs(config):
        data = add_climate_anomalies(rice, fold)
        train, val, _ = split_by_year(data, fold)
        target = fold["target_column"]
        label = f"{fold['train_end_year'] + 1}-{fold['val_end_year']}"
        predictions = {
            "baseline: district mean": district_mean(train, val, fold),
            "baseline: last year": last_year(train, val, fold),
        }
        for set_name, cols in feature_sets.items():
            for model_name, model in make_models().items():
                model.fit(train[cols], train[target])
                predictions[f"{model_name} | {set_name}"] = model.predict(val[cols])
        for name, predicted in predictions.items():
            rows.append({"fold": label, "model": name,
                         "rmse": rmse(val[target], predicted),
                         "mae": mae(val[target], predicted)})
    return pd.DataFrame(rows)


if __name__ == "__main__":
    config = load_config()
    rice = add_lag_features(build_rice_table(load_raw(), config), config)
    all_cols = feature_columns(rice, config)
    climate = [c for c in all_cols if c.startswith(SEASON_PREFIXES)]
    no_climate = [c for c in all_cols if c not in climate]
    feature_sets = {
        "no climate": no_climate,
        "anomalies": no_climate + [f"{c} anomaly" for c in climate],
    }
    scores = compare(rice, config, feature_sets)
    for metric in ("rmse", "mae"):
        table = scores.pivot(index="model", columns="fold", values=metric)
        table["mean"] = table.mean(axis=1)
        print(metric.upper())
        print(table.sort_values("mean").round(1), "\n")