def sumar(a, b):
    return a + b


def test_suma_positivos():
    assert sumar(2, 3) == 5


def test_suma_negativos():
    assert sumar(-2, -3) == -5


def test_suma_cero():
    assert sumar(0, 5) == 5
