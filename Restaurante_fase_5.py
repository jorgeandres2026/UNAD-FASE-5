# Nombre del estudiante: Jorge Andrés Ayala Herrera
# Grupo: [213022_328]
# Programa: Ingeniería de Sistemas
# Código fuente: Autoría propia

"""
Fase 5 - Evaluación Final POA
Problema 2: Promociones en menú de restaurante
Descripción: Programa modular para gestionar el menú de un restaurante mediante matrices,
aplicando un 15 % de descuento a productos de una categoría objetivo cuyo precio base
supere un umbral definido.
"""

# Constantes para los índices de la matriz
INDICE_NOMBRE = 0
INDICE_CATEGORIA = 1
INDICE_PRECIO_BASE = 2

# Parámetros de la Promoción (Configurables)
CATEGORIA_OBJETIVO = "Plato Fuerte"
UMBRAL_PRECIO = 25000.0
PORCENTAJE_DESCUENTO = 0.15

# Matriz del menú con al menos 6 productos
MENU_RESTAURANTE = [
    ["Bandeja Paisa", "Plato Fuerte", 32000.0],
    ["Sancocho de Gallina", "Plato Fuerte", 22000.0],
    ["Lomo al Trapo", "Plato Fuerte", 38000.0],
    ["Jugo Natural de Lulo", "Bebida", 8000.0],
    ["Cerveza Artesanal", "Bebida", 12000.0],
    ["Copa de Helado", "Postre", 14000.0],
    ["Flan de Leche", "Postre", 11000.0]
]


def validar_matriz(matriz):
    """
    Valida que la matriz del menú sea una lista no vacía.
    """
    if not isinstance(matriz, list):
        raise TypeError("El formato de entrada debe ser una lista.")
    if len(matriz) == 0:
        raise ValueError("La matriz del menú está vacía.")
    return True


def calcular_precio_final(producto, categoria_objetivo, umbral_precio):
    """
    Calcula el precio final de un producto aplicando un 15 % de descuento si:
    1. Pertenece a la categoría objetivo.
    2. Su precio base supera el umbral establecido.

    Parámetros:
        producto (list): Elemento [Nombre, Categoría, Precio base].
        categoria_objetivo (str): Categoría en promoción.
        umbral_precio (float): Valor mínimo para aplicar descuento.

    Retorna:
        tuple: (precio_final, aplico_descuento)
    """
    try:
        categoria = str(producto[INDICE_CATEGORIA]).strip().title()
        precio_base = float(producto[INDICE_PRECIO_BASE])
        cat_objetivo = str(categoria_objetivo).strip().title()

        # Lógica de negocio: evaluar categoría y umbral de precio
        if categoria == cat_objetivo and precio_base > umbral_precio:
            descuento = precio_base * PORCENTAJE_DESCUENTO
            precio_final = precio_base - descuento
            return precio_final, True
        else:
            return precio_base, False

    except (IndexError, ValueError, TypeError) as e:
        print(f"Error al calcular precio del producto '{producto}': {e}")
        return 0.0, False


def mostrar_reporte_promociones(matriz, categoria_objetivo, umbral_precio):
    """
    Genera y muestra en consola el informe completo de los productos y sus promociones.
    """
    try:
        validar_matriz(matriz)
        print("\n" + "=" * 75)
        print("          RESTAURANTE EL BUEN SABOR - INFORME DE PROMOCIONES")
        print("=" * 75)
        print(f" Promoción Actual: 15% Dto. en '{categoria_objetivo}' con Precio > ${umbral_precio:,.2f}")
        print("=" * 75)
        print(f"{'PRODUCTO':<23} | {'CATEGORÍA':<15} | {'PRECIO BASE':<12} | {'PRECIO FINAL':<12} | {'ESTADO':<10}")
        print("-" * 75)

        for prod in matriz:
            precio_base = float(prod[INDICE_PRECIO_BASE])
            precio_final, aplico_dto = calcular_precio_final(prod, categoria_objetivo, umbral_precio)
            estado = "15% DTO" if aplico_dto else "Normal"
            
            print(f"{prod[INDICE_NOMBRE]:<23} | {prod[INDICE_CATEGORIA]:<15} | ${precio_base:>10,.2f} | ${precio_final:>10,.2f} | {estado:<10}")

        print("=" * 75)

    except Exception as e:
        print(f"No se pudo generar el reporte del menú: {e}")


def menu_principal():
    """
    Gestiona el menú interactivo por consola.
    """
    global CATEGORIA_OBJETIVO, UMBRAL_PRECIO

    while True:
        print("\n" + "=" * 55)
        print("      SISTEMA DE GESTIÓN DE MENÚ - FASE 5 (POA)")
        print("=" * 55)
        print("1. Ver menú de productos y aplicar promociones")
        print("2. Cambiar parámetros de la promoción (Categoría / Umbral)")
        print("3. Salir")
        print("=" * 55)

        try:
            opcion = int(input("Seleccione una opción (1-3): "))

            if opcion == 1:
                mostrar_reporte_promociones(MENU_RESTAURANTE, CATEGORIA_OBJETIVO, UMBRAL_PRECIO)

            elif opcion == 2:
                print("\nCategorías disponibles: Plato Fuerte | Bebida | Postre")
                nueva_cat = input("Ingrese la nueva categoría objetivo: ").strip()
                nuevo_umbral = float(input("Ingrese el nuevo umbral de precio ($): "))
                
                if nueva_cat and nuevo_umbral >= 0:
                    CATEGORIA_OBJETIVO = nueva_cat.title()
                    UMBRAL_PRECIO = nuevo_umbral
                    print(f"\n>> Parámetros actualizados: Categoría '{CATEGORIA_OBJETIVO}' con precio mayor a ${UMBRAL_PRECIO:,.2f}.")
                else:
                    print("\n>> Entrada no válida. Se mantienen los parámetros anteriores.")

            elif opcion == 3:
                print("\nSaliendo del programa de Evaluación Final... ¡Hasta luego!")
                break
            else:
                print("ERROR: Ingrese una opción válida (1-3).")

        except ValueError:
            print("ERROR: Ingrese un valor numérico válido.")


# Punto de entrada principal
if __name__ == "__main__":
    menu_principal()
