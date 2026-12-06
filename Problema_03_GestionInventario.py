
# UNIVERSIDAD NACIONAL ABIERTA Y A DISTANCIA - UNAD
# Curso: Fundamentos de Programacion
# Fase 5 - Evaluacion Final POA
# Estudiante: Erika Eliana Rodriguez Machuca
# Problema 3: Gestion de inventario y reabastecimiento


def calcular_cantidad_pedir(stock_actual, stock_minimo):
    """Calcula la cantidad exacta que se debe solicitar."""

    if stock_actual < stock_minimo:
        cantidad = stock_minimo - stock_actual
    else:
        cantidad = 0

    return cantidad


def mostrar_informe(inventario):
    """Muestra los articulos y las cantidades a solicitar."""

    print("\n==============================================")
    print("       INFORME DE REABASTECIMIENTO")
    print("==============================================")
    print("{:<12} {:<20} {:>12}".format(
        "CODIGO", "ARTICULO", "CANTIDAD"
    ))
    print("----------------------------------------------")

    for articulo in inventario:
        codigo = articulo[0]
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]

        cantidad = calcular_cantidad_pedir(
            stock_actual, stock_minimo
        )

        print("{:<12} {:<20} {:>12}".format(
            codigo, nombre, cantidad
        ))

    print("==============================================")


inventario = [
    ["A001", "Cuadernos", 10, 30],
    ["A002", "Lapiceros", 50, 40],
    ["A003", "Carpetas", 5, 25],
    ["A004", "Marcadores", 12, 20],
    ["A005", "Borradores", 30, 30]
]


def main():
    print("SISTEMA DE GESTION DE INVENTARIO")
    print("Total de articulos registrados:", len(inventario))

    mostrar_informe(inventario)


if __name__ == "__main__":
    main()
