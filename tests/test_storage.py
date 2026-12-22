"""Pruebas unitarias para el módulo src/storage.py."""

import pytest
from src.storage import load_model, save_model


def test_save_and_load_model(tmp_path):
    """Comprueba que un modelo se guarda y se carga correctamente."""
    fake_model = {"tipo": "regresion_lineal", "coef": [1.5, -0.3], "intercept": 2.0}
    model_path = tmp_path / "models" / "test_model.pkl"

    saved_path = save_model(fake_model, model_path)
    assert saved_path.exists()

    loaded_model = load_model(model_path)
    assert loaded_model == fake_model


def test_load_model_file_not_found(tmp_path):
    """Comprueba que se lanza FileNotFoundError si el archivo no existe."""
    missing_path = tmp_path / "no_existe.pkl"
    with pytest.raises(FileNotFoundError):
        load_model(missing_path)