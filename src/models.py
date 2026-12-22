# Predicción de demanda eléctrica y evaluación de fiabilidad.
import numpy as np

REQUIRED_FEATURES = (
    "demanda_real",
    "temperatura",
    "velocidad_vento",
    "radiacion_solar",
)
LIMITE_ERROR = 0.02


class ModeloDemanda:
    def predecir(self, df, horizonte_horas=6):
        if df is None or df.empty:
            raise ValueError("Dataset de entrada está vacío")
        if horizonte_horas < 1:
            raise ValueError("El horizonte de predicción debe ser al menos 1.")

        ausentes = [col for col in REQUIRED_FEATURES if col not in df.columns]
        if ausentes:
            raise KeyError(ausentes[0])

        y = df["demanda_real"].to_numpy(dtype=float)
        t = np.arange(len(y), dtype=float)
        A = np.column_stack([t, np.ones(len(y))])
        pendiente, intercepto = np.linalg.lstsq(A, y, rcond=None)[0]

        futuro = np.arange(len(y), len(y) + horizonte_horas, dtype=float)
        previsao = pendiente * futuro + intercepto
        return np.maximum(previsao, np.finfo(float).tiny)


class OptimizadorModelos:
    def fiabilidade_baixa(self, error, limite=LIMITE_ERROR):
        return error > limite
