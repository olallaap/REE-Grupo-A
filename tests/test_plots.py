import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import pytest

from src.plots import plot_demanda, plot_desviaciones


@pytest.fixture
def datos():
    fechas = pd.date_range("2026-12-01", periods=3, freq="h")

    return pd.DataFrame(
        {
            "Real": [100, 120, 140],
            "Programada": [105, 115, 135],
            "Prevista": [98, 118, 138],
        },
        index=fechas,
    )


@pytest.fixture(autouse=True)
def cerrar_figuras():
    yield
    plt.close("all")


def test_grafica_demanda_real(datos):
    fig, ax = plot_demanda(datos[["Real"]])

    assert len(ax.lines) == 1
    assert list(ax.lines[0].get_ydata()) == [100, 120, 140]


def test_grafica_comparativa(datos):
    fig, ax = plot_demanda(datos)

    assert len(ax.lines) == 3
    assert ax.lines[0].get_label() == "Demanda real"
    assert ax.lines[1].get_label() == "Demanda programada"
    assert ax.lines[2].get_label() == "Demanda prevista"


def test_grafica_predicciones(datos):
    fig, ax = plot_demanda(datos, predicciones=[150, 160])

    assert len(ax.lines) == 4
    assert list(ax.lines[-1].get_ydata()) == [150, 160]
    assert ax.lines[-1].get_label() == "Prediccion del modelo"

    fechas_esperadas = pd.date_range(
        start=datos.index[-1], periods=3, freq="h"
    )[1:]

    assert pd.DatetimeIndex(
        ax.lines[-1].get_xdata()
    ).equals(fechas_esperadas)


def test_grafica_desviaciones(datos):
    fig, ax = plot_desviaciones(datos)

    assert list(ax.lines[0].get_ydata()) == [2, 2, 2]


def test_nombre_columna_modelo(datos):
    datos = datos.rename(columns={"Real": "demanda_real"})
    fig, ax = plot_demanda(datos)

    assert list(ax.lines[0].get_ydata()) == [100, 120, 140]


def test_datos_vacios():
    with pytest.raises(ValueError):
        plot_demanda(pd.DataFrame())


def test_columna_real_inexistente(datos):
    with pytest.raises(ValueError):
        plot_demanda(datos.drop(columns=["Real"]))


def test_indice_incorrecto(datos):
    with pytest.raises(ValueError):
        plot_demanda(datos.reset_index(drop=True))


@pytest.mark.parametrize(
    "predicciones",
    [[], [np.nan], [[100, 120]]],
)
def test_predicciones_invalidas(datos, predicciones):
    with pytest.raises(ValueError):
        plot_demanda(datos, predicciones=predicciones)