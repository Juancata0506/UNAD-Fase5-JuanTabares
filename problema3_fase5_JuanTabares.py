# ==============================================================================
# Nombre del estudiante: Juan Camilo Tabares Delgado
# Grupo: 213022A_2204
# Programa: Ingeniería de Sistemas
# Código Fuente: autoría propia
# Asignatura: Fundamentos de Programación (Código 213022)
# Fase 5 - Evaluación Final POA
# Problema 3: Sistema de Control y Reabastecimiento de Inventario
# ==============================================================================

def inicializar_inventario():
    """
    Inicializa y retorna la matriz de datos con los artículos del inventario.
    Formato por fila: [Código, Nombre, Stock Actual, Stock Mínimo Requerido]
    Cumple con el requisito de contener al menos 5 artículos.
    """
    matriz_inventario = [
        ["ART-001", "Teclado Mecánico RGB", 14, 20],
        ["ART-002", "Mouse Óptico Inalámbrico", 25, 15],
        ["ART-003", "Monitor Gamer 24 pulgadas", 6, 12],
        ["ART-004", "Auriculares con Micrófono", 8, 10],
        ["ART-005", "Cámara Web Full HD 1080p", 4, 15],
        ["ART-006", "Disco Sólido SSD 1TB NVMe", 18, 10]
    ]
    return matriz_inventario


def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    """
    Calcula la cantidad exacta de unidades a reabastecer para un artículo.
    
    Lógica de negocio:
    - Si el stock actual es menor que el stock mínimo, se debe pedir: (stock_minimo - stock_actual).
    - Si el stock actual es mayor o igual al stock mínimo, la cantidad a pedir es 0.
    
    Parámetros:
        stock_actual (int): Unidades disponibles actualmente en bodega.
        stock_minimo (int): Nivel mínimo de seguridad requerido.
        
    Retorna:
        int: Cantidad exacta de unidades a solicitar.
    """
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


def clasificar_estado(cantidad_a_pedir):
    """
    Retorna el estado de reabastecimiento en función de la cantidad requerida.
    """
    if cantidad_a_pedir > 0:
        return "REABASTECER"
    else:
        return "SUFICIENTE"


def generar_informe_reabastecimiento(matriz_articulos):
    """
    Procesa la matriz de inventario y genera un informe estructurado por consola.
    Muestra el código, nombre del artículo, stock actual, stock mínimo,
    la cantidad exacta a pedir y el estado del reabastecimiento.
    """
    print("=" * 80)
    print("      SISTEMA DE GESTIÓN DE INVENTARIOS Y REABASTECIMIENTO (FASE 5)")
    print("=" * 80)
    print(f"{'Código':<10} | {'Nombre del Artículo':<28} | {'Stock':<6} | {'Mínimo':<6} | {'Pedir':<6} | {'Estado'}")
    print("-" * 80)

    total_articulos = len(matriz_articulos)
    total_unidades_a_pedir = 0
    articulos_a_pedir = 0

    for fila in matriz_articulos:
        codigo = fila[0]
        nombre = fila[1]
        stock_actual = fila[2]
        stock_minimo = fila[3]

        cantidad_pedir = calcular_cantidad_a_pedir(stock_actual, stock_minimo)
        estado = clasificar_estado(cantidad_pedir)

        total_unidades_a_pedir += cantidad_pedir
        if cantidad_pedir > 0:
            articulos_a_pedir += 1

        print(f"{codigo:<10} | {nombre:<28} | {stock_actual:<6} | {stock_minimo:<6} | {cantidad_pedir:<6} | {estado}")

    print("=" * 80)
    print("                         RESUMEN EJECUTIVO")
    print("=" * 80)
    print(f" Total de artículos evaluados en inventario : {total_articulos}")
    print(f" Artículos que requieren reabastecimiento  : {articulos_a_pedir}")
    print(f" Artículos con stock suficiente            : {total_articulos - articulos_a_pedir}")
    print(f" Total de unidades físicas a solicitar     : {total_unidades_a_pedir} unidades")
    print("=" * 80 + "\n")


def main():
    """Función principal de ejecución del programa."""
    inventario = inicializar_inventario()
    generar_informe_reabastecimiento(inventario)


if __name__ == "__main__":
    main()
