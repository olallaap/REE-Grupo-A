from pathlib import Path


def test_estructura_proyecto():
    raiz = Path(__file__).resolve().parents[1]

    assert (raiz / "src").is_dir()
    assert (raiz / "tests").is_dir()
    assert (raiz / "docs").is_dir()
    assert (raiz / ".github" / "workflows").is_dir()
    assert (raiz / "README.md").is_file()
    assert (raiz / "requirements.txt").is_file()


def test_importacion_codigo_fuente():
    import src

    assert src is not None