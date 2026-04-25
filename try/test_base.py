import pytest

# Usamos parametrize para probar múltiples escenarios en un solo test
@pytest.mark.parametrize("array_a, array_b, expected", [
    ([10, 20, 30], [10, 20, 30], True),   # Idénticos
    ([10, 20, 30], [30, 20, 10], False),  # Mismos elementos, diferente orden
    ([1, 2], [1, 3], False),              # Un elemento diferente
    (["A", "B"], ["A", "B"], True)        # Strings idénticos
])
def test_compare_arrays_exact_position(array_a, array_b, expected):
    """
    Verifica si dos arrays tienen los mismos elementos en las mismas posiciones.
    """
    # En Python, la comparación de listas con '==' ya valida:
    # 1. Longitud
    # 2. Contenido
    # 3. Orden (posiciones)
    is_equal = (array_a == array_b)
    
    assert is_equal == expected, f"Fallo al comparar {array_a} con {array_b}"

def test_manual_loop_comparison_v1():
    """
    Versión manual para ver paso a paso la comparación por posición.
    """
    list_1 = ["admin", "merchant", "user","transaction ","bank","account"]
    list_2 = ["admin", "merchant", "user","transaction ","bank","account"]

    # Validamos longitud primero
    assert len(list_1) == len(list_2), "Los arrays tienen longitudes diferentes"

    # Validamos posición por posición
    for i in range(len(list_1)):
        assert list_1[i] == list_2[i], f"Diferencia en índice {i}: {list_1[i]} != {list_2[i]}"


def test_manual_loop_comparison_v2():
    """
    Versión manual para ver paso a paso la comparación por posición.
    """
    list_1 = ["admin", "merchant", "user0","transaction ","bank0","account"]
    list_2 = ["admin", "merchant", "user1","transaction ","bank1","account"]

    # Validamos longitud primero
    assert len(list_1) == len(list_2), "Los arrays tienen longitudes diferentes"
    res = ""
    passed = True
    # Validamos posición por posición
    for i in range( len( list_1 ) ):
        if( list_1[i] != list_2[i] ):
            if( not passed ):
                res += ","
            res += f"{list_1[i]} != {list_2[i]}"
            passed = False
    assert passed, f" The Following values are not the same: {res}"

