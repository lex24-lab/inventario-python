# Matriz de artículos
articulos = [
    ["A001", "Teclado", 5, 10],
    ["A002", "Mouse", 12, 10],
    ["A003", "Monitor", 3, 8],
    ["A004", "Impresora", 7, 7],
    ["A005", "USB", 2, 6]
]

# Función para calcular cantidad a pedir
def calcular_pedido(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0

# Mostrar reporte
print("REPORTE DE REABASTECIMIENTO\n")

for articulo in articulos:
    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad_pedir = calcular_pedido(stock_actual, stock_minimo)

    print("Artículo:", nombre)
    print("Cantidad a solicitar:", cantidad_pedir)
    print("---------------------------")
    