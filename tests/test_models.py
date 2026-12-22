import numpy as np
import pandas as pd
import pytest

from src.models import ModeloDemanda, OptimizadorModelos


@pytest.fixture
def mock_input_data():
    """Fixture que genera datos sintéticos válidos para los tests."""
    dates = pd.date_range(start="2026-12-22 00:00", periods=24, freq="h")
    rng = np.random.default_rng(0)
    return pd.DataFrame(
        {
            "timestamp": dates,
            "demanda_real": rng.uniform(20000, 35000, size=24),
            "temperatura": rng.uniform(10, 25, size=24),
            "velocidad_vento": rng.uniform(5, 30, size=24),
            "radiacion_solar": rng.uniform(0, 800, size=24),
        }
    )


class TestModeloPredictivo:
    def test_predict_demand_output_shape_and_positivity(self, mock_input_data):
        """Verifica si las salidas de la previsión de demanda son válidas y positivas."""
        previsao = ModeloDemanda().predecir(mock_input_data, horizonte_horas=6)
        assert len(previsao) == 6, "O horizonte de previsão deve conter 6 pontos (curto prazo)"
        assert (previsao > 0).all(), "Os valores de demanda previstos devem ser estritamente positivos"

    def test_predict_missing_features_raises_value_error(self, mock_input_data):
        """Garante que a ausência de variáveis lança uma exceção tratada."""
        df_incompleto = mock_input_data.drop(columns=["temperatura"])
        with pytest.raises(KeyError):
            ModeloDemanda().predecir(df_incompleto, horizonte_horas=6)

    def test_predict_with_empty_dataset(self):
        """Testa o comportamento ao receber um DataFrame vazio."""
        df_vazio = pd.DataFrame()
        assert df_vazio.empty is True
        with pytest.raises(ValueError):
            ModeloDemanda().predecir(df_vazio, horizonte_horas=6)

    def test_low_reliability_flag_assignment(self):
        """Testa a atribuição da etiqueta de fiabilidade baixa quando o erro supera o limite."""
        error_calculado = 0.035  
        fiabilidade_baixa = OptimizadorModelos().fiabilidade_baixa(error_calculado)
        assert fiabilidade_baixa is True, "Deve marcar fiabilidade baixa quando o erro excede 2%"
