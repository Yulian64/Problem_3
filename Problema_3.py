from typing import List, Sequence, Tuple, Union


def calcular_cantidad_pedir(stock_actual: int, stock_minimo: int) -> int:
    """Calcula cuánto pedir para alcanzar el stock mínimo."""
    if (
        not isinstance(stock_actual, int)
        or isinstance(stock_actual, bool)
        or not isinstance(stock_minimo, int)
        or isinstance(stock_minimo, bool)
    ):
        raise TypeError("El stock actual y el stock mínimo deben ser enteros.")
    if stock_actual < 0 or stock_minimo < 0:
        raise ValueError("El stock actual y el stock mínimo no pueden ser negativos.")

    return max(stock_minimo - stock_actual, 0)


def generar_reporte_reabastecimiento(
    inventario: Sequence[Sequence[object]],
) -> List[Tuple[str, str, int]]:
    """Valida el inventario y devuelve código, nombre y cantidad a pedir."""
    reporte = []

    for numero_fila, articulo in enumerate(inventario, start=1):
        if len(articulo) != 4:
            raise ValueError(
                f"El artículo en la fila {numero_fila} debe tener cuatro campos."
            )

        codigo, nombre, stock_actual, stock_minimo = articulo
        if not isinstance(codigo, str) or not codigo.strip():
            raise ValueError(f"El código de la fila {numero_fila} no es válido.")
        if not isinstance(nombre, str) or not nombre.strip():
            raise ValueError(f"El nombre de la fila {numero_fila} no es válido.")
        if (
            not isinstance(stock_actual, int)
            or isinstance(stock_actual, bool)
            or not isinstance(stock_minimo, int)
            or isinstance(stock_minimo, bool)
        ):
            raise TypeError(f"El stock de la fila {numero_fila} debe ser entero.")

        cantidad_a_pedir = calcular_cantidad_pedir(stock_actual, stock_minimo)
        reporte.append((codigo, nombre, cantidad_a_pedir))

    return reporte


def imprimir_reporte_reabastecimiento(
    reporte: Sequence[Tuple[str, str, int]],
) -> None:
    """Muestra el reporte de reabastecimiento."""
    print("=== REPORTE DE REABASTECIMIENTO DE INVENTARIO ===")
    print(f"{'Código':<10} | {'Artículo':<25} | {'Cantidad a Pedir':>16}")
    print("-" * 60)

    for codigo, nombre, cantidad_a_pedir in reporte:
        print(f"{codigo:<10} | {nombre:<25} | {cantidad_a_pedir:>16}")


def main() -> None:
    inventario: List[List[Union[str, int]]] = [
        ["A001", "Teclado mecánico", 40, 100],
        ["A002", "Mouse inalámbrico", 98, 100],
        ["A003", "Monitor 24 pulgadas", 30, 50],
        ["A004", "Memoria RAM 16GB", 30, 120],
        ["A005", "Audífonos diadema", 50, 50],
        ["A006", "Disco duro SSD 1TB", 29, 30],
        ["A007", "Tarjeta gráfica RX 7600", 14, 25],
        ["A008", "Fuente de poder 650W", 35, 20],
        ["A009", "Placa base ATX", 10, 150],
        ["A010", "Cámara web HD", 55, 50],
    ]

    reporte = generar_reporte_reabastecimiento(inventario)
    imprimir_reporte_reabastecimiento(reporte)


if __name__ == "__main__":
    main()
