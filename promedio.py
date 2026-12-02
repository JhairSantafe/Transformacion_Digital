"""Módulo para calcular el promedio de una lista de números.

Autor: Jhair Alexander Santafé Hinojosa
Asignatura: Cultura Digital y Sociedad - UNACH
"""


def calcular_promedio(numeros):
    """Calcula el promedio aritmético de una lista de números.

    El promedio se obtiene dividiendo la suma de todos los elementos
    entre la cantidad de elementos de la lista.

    Args:
        numeros (list[int | float]): Lista no vacía de valores numéricos.

    Returns:
        float: Promedio aritmético de los valores recibidos.

    Raises:
        ValueError: Si la lista está vacía.
        TypeError: Si algún elemento no es un número (int o float).

    Examples:
        >>> calcular_promedio([8, 9, 10])
        9.0
        >>> calcular_promedio([2.5, 3.5])
        3.0
    """
    if len(numeros) == 0:
        raise ValueError("La lista no puede estar vacía.")

    for valor in numeros:
        # bool es subclase de int, por eso se excluye de forma explícita
        if isinstance(valor, bool) or not isinstance(valor, (int, float)):
            raise TypeError(f"Valor no numérico encontrado: {valor!r}")

    return sum(numeros) / len(numeros)


if __name__ == "__main__":
    notas = [8.5, 9.0, 7.5, 10.0]
    print(f"Notas: {notas}")
    print(f"Promedio: {calcular_promedio(notas):.2f}")
