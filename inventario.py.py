# Fase 5 - Evaluación Final POA
# Problema 3: Inventario - Reabastecimiento de artículos

# Matriz: [Código, Nombre, Stock actual, Stock mínimo requerido]
inventario = [
    ["A001", "Teclado", 15, 20],
    ["A002", "Mouse", 30, 25],
    ["A003", "Monitor", 4, 10],
    ["A004", "Cable HDMI", 0, 12],
    ["A005", "Memoria USB", 50, 50],
    ["A006", "Impresora", 2, 5],
]


def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    """Retorna la cantidad exacta a pedir de un artículo."""
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    return 0


def mostrar_reporte(matriz):
    """Recorre la matriz y muestra el nombre y la cantidad a pedir."""
    print("=" * 40)
    print("   REPORTE DE REABASTECIMIENTO")
    print("=" * 40)
    print(f"{'Artículo':<20}{'Cantidad a pedir':>18}")
    print("-" * 40)

    for fila in matriz:
        nombre = fila[1]
        stock_actual = fila[2]
        stock_minimo = fila[3]
        cantidad = calcular_cantidad_a_pedir(stock_actual, stock_minimo)
        print(f"{nombre:<20}{cantidad:>18}")

    print("=" * 40)


mostrar_reporte(inventario)
