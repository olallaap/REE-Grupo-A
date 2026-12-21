import pandas as pd
import pytest

from src.data import (
    add_lag_features,
    add_time_step,
    build_features,
    load_csv,
    resample_series,
    validate_series,
)


@pytest.fixture
def csv_valido(tmp_path):
    ruta = tmp_path / "demanda.csv"
    ruta.write_text(
        "Hora,Real\n"
        "2023-10-03 00:00,23402\n"
        "2023-10-01 00:00,0\n"
        "2023-10-02 00:00,21023\n"
    )
    return ruta


@pytest.fixture
def serie():
    idx = pd.date_range("2023-10-01", periods=5, freq="D")
    return pd.DataFrame({"Real": [10, 20, 30, 40, 50]}, index=idx)


def test_load_csv_ordena_e_indexa_por_fecha(csv_valido):
    df = load_csv(csv_valido)
    assert df.index.is_monotonic_increasing
    assert df["Real"].iloc[0] == 0
    assert len(df) == 3


def test_load_csv_fichero_inexistente(tmp_path):
    with pytest.raises(FileNotFoundError):
        load_csv(tmp_path / "no_existe.csv")


def test_load_csv_sin_columna_fecha(tmp_path):
    ruta = tmp_path / "x.csv"
    ruta.write_text("dia,Real\n2023-10-01,5\n")
    with pytest.raises(ValueError):
        load_csv(ruta)


def test_load_csv_fechas_invalidas(tmp_path):
    ruta = tmp_path / "x.csv"
    ruta.write_text("Hora,Real\nno-es-fecha,5\n")
    with pytest.raises(ValueError):
        load_csv(ruta)


def test_validate_series_rechaza_vacios(serie):
    serie.iloc[2, 0] = None
    with pytest.raises(ValueError):
        validate_series(serie, "Real")


def test_validate_series_rechaza_no_numerica():
    df = pd.DataFrame({"Real": ["a", "b"]})
    with pytest.raises(ValueError):
        validate_series(df, "Real")


def test_add_time_step(serie):
    out = add_time_step(serie)
    assert list(out["t"]) == [0, 1, 2, 3, 4]


def test_add_lag_features_un_retardo(serie):
    out = add_lag_features(serie, "Real", lags=1)
    assert len(out) == 4
    assert list(out["Real_lag1"]) == [10, 20, 30, 40]


def test_add_lag_features_retardo_invalido(serie):
    with pytest.raises(ValueError):
        add_lag_features(serie, "Real", lags=0)


def test_build_features_devuelve_t_y_retardos(serie):
    out = build_features(serie, "Real", lags=2)
    assert {"t", "Real_lag1", "Real_lag2"} <= set(out.columns)
    assert len(out) == 3


def test_resample_series_pasa_de_5_minutos_a_horas():
    idx = pd.date_range("2025-01-01 00:00", periods=24, freq="5min")
    df = pd.DataFrame({"Real": range(24)}, index=idx)
    out = resample_series(df, "h")
    assert len(out) == 2
    assert out["Real"].iloc[0] == pytest.approx(5.5)