"""Módulo para persistencia (guardar y cargar) de modelos entrenados."""

from pathlib import Path
from typing import Any
import pickle


def save_model(model: Any, filepath: str | Path) -> Path:
    """Guarda un modelo en disco utilizando pickle."""
    path = Path(filepath)
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "wb") as file:
        pickle.dump(model, file)
    return path.resolve()


def load_model(filepath: str | Path) -> Any:
    """Carga un modelo previamente guardado desde disco."""
    path = Path(filepath)
    if not path.exists():
        raise FileNotFoundError(f"No se encontró el archivo del modelo en: {path}")
    with open(path, "rb") as file:
        return pickle.load(file)