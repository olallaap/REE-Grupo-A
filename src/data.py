#Carga, validación y preparación de series temporales desde ficheros CSV.
import pandas as pd


DATE_COL = "Hora"
VALUE_COL = "Real"


def load_csv(path, date_col=DATE_COL, sep=","):
    
    df = pd.read_csv(path, sep=sep)
    if df.empty:
        raise ValueError("El fichero CSV no contiene datos.")
    if date_col not in df.columns:
        raise ValueError(f"No existe la columna de fechas '{date_col}'.")

    try:
        df[date_col] = pd.to_datetime(df[date_col])
    except (ValueError, TypeError) as exc:
        raise ValueError(f"La columna '{date_col}' contiene fechas no válidas.") from exc

    return df.sort_values(date_col).set_index(date_col)


def validate_series(df, value_col):
    if value_col not in df.columns:
        raise ValueError(f"No existe la columna '{value_col}'.")
    if not pd.api.types.is_numeric_dtype(df[value_col]):
        raise ValueError(f"La columna '{value_col}' no es numérica.")
    if df[value_col].isna().any():
        raise ValueError(f"La columna '{value_col}' contiene valores vacíos.")
    return df


def add_time_step(df):
    out = df.copy()
    out["t"] = range(len(out))
    return out


def add_lag_features(df, col, lags=1):
    if col not in df.columns:
        raise ValueError(f"No existe la columna '{col}'.")
    if lags < 1:
        raise ValueError("El número de retardos debe ser al menos 1.")

    out = df.copy()
    for n in range(1, lags + 1):
        out[f"{col}_lag{n}"] = out[col].shift(n)
    return out.dropna()


def build_features(df, col, lags=1):
    validate_series(df, col)
    return add_lag_features(add_time_step(df), col, lags)


def resample_series(df, rule="h"):
    return df.resample(rule).mean(numeric_only=True).dropna()