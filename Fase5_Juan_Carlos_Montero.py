# Curso: Fundamentos de Programación (213022) - Fase 5 Evaluación Final POA
# Problema 3: Control y reabastecimiento de inventario
# Nombre: juan Carlos Montero
# CC: 1019096342

#Muestra en pantalla la tabla con el estado actual del inventario.
def mostrar_inventario(inventario):
    """Muestra en pantalla la tabla con el estado actual del inventario."""
    print("=== INVENTARIO ACTUAL DE PRODUCTOS ===")
    print(
        f"{'Código':<10} {'Nombre del artículo':<24} {'Stock actual':<15} {'Stock mínimo':<15}"
    )
    print("-" * 67)
    for articulo in inventario:
        print(
            f"{articulo[0]:<10} {articulo[1]:<24} {articulo[2]:<15} {articulo[3]:<15}"
        )
    print("-" * 67 + "\n")

# Función que determina la cantidad exacta a solicitar para un artículo.
def calcular_cantidad_pedir(stock_actual, stock_minimo):
    """Determina la cantidad exacta a solicitar para un artículo.

    Si el stock actual es menor al mínimo requerido, retorna la diferencia.
    De lo contrario, retorna 0.
    """
    if stock_actual < stock_minimo:
        cantidad_pedir = stock_minimo - stock_actual
    else:
        cantidad_pedir = 0
    return cantidad_pedir

# Función principal que ejecuta el programa.
def main():
    # Matriz: [Código del artículo, Nombre del artículo, Stock actual, Stock mínimo requerido]
    inventario = [
        ["ART-01", "Teclado inalámbrico", 4, 10],
        ["ART-02", "Mouse óptico", 15, 12],
        ["ART-03", "Monitor 24 pulgadas", 3, 5],
        ["ART-04", "Cable HDMI 2m", 8, 8],
        ["ART-05", "Disco SSD 500GB", 2, 7],
        ["ART-06", "Memoria USB 64GB", 20, 10],
    ]

    # 1. Mostrar primero la tabla con el inventario inicial
    mostrar_inventario(inventario)

    # 2. Calcular y mostrar el reporte de reabastecimiento
    print("=== REPORTE DE REABASTECIMIENTO ===")
    print(f"{'Nombre del artículo':<24} {'Cantidad exacta a solicitar':<28}")
    print("-" * 52)
    # Iterar sobre cada artículo en el inventario y calcular la cantidad a solicitar

    for articulo in inventario:
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]

        # Llamado a la función que aplica la lógica de negocio
        cantidad_solicitar = calcular_cantidad_pedir(
            stock_actual, stock_minimo
        )
        print(f"{nombre:<24} {cantidad_solicitar} unidades")


if __name__ == "__main__":
    main()