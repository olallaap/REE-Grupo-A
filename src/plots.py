# Visualizacion de la demanda electrica.

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from src.data import validate_series


def preparar_datos(df):
    if df is None or df.empty:
        raise ValueError("No hay datos para representar.")

    if not isinstance(df.index, pd.DatetimeIndex):
        raise ValueError("El indice debe contener fechas.")

    if df.index.hasnans:
        raise ValueError("El indice contiene fechas invalidas.")

    return df.sort_index()


def columna_real(df):
    for col in ("Real", "demanda_real"):
        if col in df.columns:
            return col

    raise ValueError("No existe la columna de demanda real.")


def plot_demanda(df, predicciones=None, frecuencia="h"):
    """Representa la demanda real y las series disponibles."""
    datos = preparar_datos(df)
    real = columna_real(datos)

    series = [(real, "Demanda real")]

    for alternativas, etiqueta in (
        (("Programada", "demanda_programada"), "Demanda programada"),
        (("Prevista", "demanda_prevista"), "Demanda prevista"),
    ):
        for col in alternativas:
            if col in datos.columns:
                series.append((col, etiqueta))
                break

    for col, _ in series:
        validate_series(datos, col)

    if predicciones is not None:
        predicciones = np.asarray(predicciones, dtype=float)

        if (
            predicciones.ndim != 1
            or predicciones.size == 0
            or not np.isfinite(predicciones).all()
        ):
            raise ValueError("Las predicciones no son validas.")

        fechas_futuras = pd.date_range(
            start=datos.index[-1],
            periods=len(predicciones) + 1,
            freq=frecuencia,
        )[1:]

    fig, ax = plt.subplots(figsize=(10, 5))

    for col, etiqueta in series:
        ax.plot(datos.index, datos[col], label=etiqueta)

    if predicciones is not None:
        ax.plot(
            fechas_futuras,
            predicciones,
            linestyle="--",
            label="Prediccion del modelo",
        )

    ax.set_title("Visualizacion de la demanda electrica")
    ax.set_xlabel("Fecha y hora")
    ax.set_ylabel("Demanda electrica")
    ax.legend()
    ax.grid(True, alpha=0.3)
    fig.autofmt_xdate()
    fig.tight_layout()

    return fig, ax


def plot_desviaciones(df, prevista_col="Prevista"):
    """Representa la diferencia entre demanda real y prevista."""
    datos = preparar_datos(df)
    real = columna_real(datos)

    validate_series(datos, real)
    validate_series(datos, prevista_col)

    desviaciones = datos[real] - datos[prevista_col]

    fig, ax = plt.subplots(figsize=(10, 5))
    ax.plot(datos.index, desviaciones, color="orange")
    ax.axhline(0, color="black", linestyle="--")
    ax.set_title("Desviaciones de la demanda electrica")
    ax.set_xlabel("Fecha y hora")
    ax.set_ylabel("Demanda real - prevista")
    ax.grid(True, alpha=0.3)
    fig.autofmt_xdate()
    fig.tight_layout()

    return fig, ax