import pandas as pd

SEASON_PREFIXES = ("Winter", "Summer", "Rainy", "Autumn")


def add_lag_features(df, config):
    district = config["district_column"]
    year = config["year_column"]
    target = config["target_column"]
    out = df.copy()
    for k in (1, 2, 3):
        past = df[[district, year, target]].copy()
        past[year] = past[year] + k
        past = past.rename(columns={target: f"yield_lag{k}"})
        out = out.merge(past, on=[district, year], how="left")
    lags = ["yield_lag1", "yield_lag2", "yield_lag3"]
    out["yield_mean3"] = out[lags].mean(axis=1)
    return out


def feature_columns(df, config):
    seasonal = [c for c in df.columns if c.startswith(SEASON_PREFIXES)]
    base = [
        config["year_column"],
        "State Code",
        config["area_column"],
        "GROSS CROPPED AREA (1000 ha)",
        "GROSS IRRIGATED AREA (1000 ha)",
        "NITROGEN CONSUMPTION (tons)",
        "PHOSPHATE CONSUMPTION (tons)",
        "POTASH CONSUMPTION (tons)",
    ]
    lags = ["yield_lag1", "yield_lag2", "yield_lag3", "yield_mean3"]
    return base + lags + seasonal


def add_climate_anomalies(df, config):
    district = config["district_column"]
    year = config["year_column"]
    climate = [c for c in df.columns if c.startswith(SEASON_PREFIXES)]
    train = df[df[year] <= config["train_end_year"]]
    normals = train.groupby(district)[climate].mean()
    aligned = normals.reindex(df[district])
    aligned.index = df.index
    anomalies = (df[climate] - aligned).add_suffix(" anomaly")
    return pd.concat([df, anomalies], axis=1)