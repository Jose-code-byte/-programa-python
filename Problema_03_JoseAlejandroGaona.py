"""
Fundamentos de Programación (213022) - UNAD
Fase 5 - Evaluación Final POA
Problema 3: Reabastecimiento de inventario.
Estudiante: José Alejandro Gaona Pérez

El programa recorre una matriz de inventario con el formato
[Código del artículo, Nombre del artículo, Stock actual, Stock mínimo requerido],
determina la cantidad exacta que se debe pedir de cada artículo y muestra
una lista con el nombre del artículo y la cantidad a solicitar.
"""

# Matriz de inventario (6 artículos). Cada fila es un artículo.
INVENTARIO = [
    ["A001", "Cuaderno argollado", 25, 30],
    ["A002", "Lapicero azul", 120, 100],
    ["A003", "Resma de papel carta", 8, 15],
    ["A004", "Marcador permanente", 15, 15],  # stock igual al mínimo
    ["A005", "Carpeta plástica", 0, 20],      # sin existencias
    ["A006", "Calculadora científica", 4, 6],
]

# Posiciones de cada dato dentro de una fila de la matriz.
COL_CODIGO = 0
COL_NOMBRE = 1
COL_STOCK_ACTUAL = 2
COL_STOCK_MINIMO = 3


def validar_cantidad(valor, campo):
    """Convierte un valor a entero y verifica que no sea negativo.

    Parámetros:
        valor: dato recibido (int o str numérico, p. ej. "8").
        campo (str): nombre del dato, usado en el mensaje de error.
    Retorna:
        int: la cantidad como número entero.
    Lanza:
        ValueError: si el valor no es numérico o es negativo.
    """
    try:
        cantidad = int(valor)
    except (ValueError, TypeError):
        raise ValueError(f"{campo} debe ser numérico (se recibió {valor!r})")
    if cantidad < 0:
        raise ValueError(f"{campo} no puede ser negativo ({cantidad})")
    return cantidad


def calcular_cantidad_pedir(stock_actual, stock_minimo):
    """Calcula la cantidad exacta que se debe pedir de un artículo.

    Parámetros:
        stock_actual (int): unidades disponibles.
        stock_minimo (int): unidades mínimas requeridas.
    Retorna:
        int: stock_minimo - stock_actual si el stock actual es menor
        que el mínimo; 0 si es mayor o igual.
    """
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    return 0


def generar_lista_pedidos(inventario):
    """Recorre la matriz y calcula la cantidad a pedir de cada artículo.

    Parámetros:
        inventario (list[list]): matriz con filas
            [código, nombre, stock actual, stock mínimo].
    Retorna:
        tuple: (pedidos, errores)
            pedidos (list[tuple]): (nombre, cantidad a pedir) por artículo.
            errores (list[str]): mensajes de las filas con datos inválidos.
    """
    pedidos = []
    errores = []
    for posicion, fila in enumerate(inventario, start=1):
        try:
            codigo = fila[COL_CODIGO]
            nombre = fila[COL_NOMBRE]
            stock_actual = validar_cantidad(fila[COL_STOCK_ACTUAL], "el stock actual")
            stock_minimo = validar_cantidad(fila[COL_STOCK_MINIMO], "el stock mínimo")
            cantidad = calcular_cantidad_pedir(stock_actual, stock_minimo)
            pedidos.append((nombre, cantidad))
        except IndexError:
            errores.append(f"Fila {posicion}: la fila está incompleta")
        except ValueError as error:
            errores.append(f"Fila {posicion}: {error}")
    return pedidos, errores


def mostrar_informe(pedidos, errores):
    """Imprime la lista de pedidos y, si los hay, los errores encontrados.

    Parámetros:
        pedidos (list[tuple]): (nombre, cantidad a pedir) por artículo.
        errores (list[str]): mensajes de filas con datos inválidos.
    """
    print("=== Lista de reabastecimiento de inventario ===")
    total_unidades = 0
    articulos_a_pedir = 0
    for nombre, cantidad in pedidos:
        print(f"Artículo: {nombre} | Cantidad a pedir: {cantidad}")
        total_unidades += cantidad
        if cantidad > 0:
            articulos_a_pedir += 1
    print("-----------------------------------------------")
    print(f"Artículos por reabastecer: {articulos_a_pedir} de {len(pedidos)}")
    print(f"Total de unidades a pedir: {total_unidades}")
    for mensaje in errores:
        print(f"Error: {mensaje}")


def main():
    """Punto de entrada: calcula y muestra los pedidos del inventario."""
    pedidos, errores = generar_lista_pedidos(INVENTARIO)
    mostrar_informe(pedidos, errores)


if __name__ == "__main__":
    main()
