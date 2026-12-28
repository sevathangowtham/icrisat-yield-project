import pandas as pd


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

SEASON_PREFIXES = ("Winter", "Summer", "Rainy", "Autumn")


SEASON_PREFIXES = ("Winter", "Summer", "Rainy", "Autumn")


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