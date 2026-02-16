#!/usr/bin/env python3
"""
El siguiente programa es un calculador de ventas
totales recibiendo dos archivos JSON
como input uno con un catalogo de productos y sus precios,
y otro con una lista de las ventas de  cada producto,
cuenta con manejo de errores de archivo y de productos faltantes

Forma de correr:
python computeSales.py priceCatalogue.json salesRecord.json
"""

import sys
import json
import time


def cargar_json(ruta_archivo):
    """Carga un archivo JSON y maneja errores."""
    try:
        with open(ruta_archivo, 'r', encoding='utf-8') as archivo:
            return json.load(archivo)
    except FileNotFoundError:
        print(f"El archivo {ruta_archivo} no existe.")
    except json.JSONDecodeError:
        print(f"El archivo {ruta_archivo} no es un JSON válido.")
    except OSError as error:
        print(f"Error del sistema al leer {ruta_archivo}: {error}")
    return None


def construir_diccionario_precios(lista_catalogo):
    """Regresa un diccionario con los precios de los productos"""
    diccionario_precios = {}

    for producto in lista_catalogo:
        try:
            nombre_producto = producto["nombre"]
            precio_producto = float(producto["precio"])
            diccionario_precios[nombre_producto] = precio_producto
        except (KeyError, ValueError, TypeError):
            print(f"Error en catálogo: dato inválido {producto}")
            continue

    return diccionario_precios


def calcular_total_ventas(lista_ventas, diccionario_precios):
    """Calcula el total de todas las ventas."""
    total_general = 0.0

    for venta in lista_ventas:
        try:
            nombre_producto = venta["nombre"]
            cantidad = float(venta["cantidad"])

            if nombre_producto not in diccionario_precios:
                print(f"Advertencia: Producto '{nombre_producto}' "
                      "no encontrado en catálogo.")
                continue

            precio_unitario = diccionario_precios[nombre_producto]
            total_general += precio_unitario * cantidad

        except (KeyError, ValueError, TypeError):
            print(f"Error en registro de venta: dato inválido {venta}")
            continue

    return total_general


def guardar_resultados(texto_resultados):
    """Guarda los resultados en SalesResults.txt."""
    try:
        with open("SalesResults.txt", "w", encoding="utf-8") as archivo:
            archivo.write(texto_resultados)
    except OSError as error:
        print(f"Error al guardar resultados: {error}")


def main():
    """Función principal del programa."""
    if len(sys.argv) != 3:
        print("Forma correcta de correr:")
        print("python computeSales.py priceCatalogue.json "
              "salesRecord.json")
        sys.exit(1)

    inicio_tiempo = time.time()

    archivo_catalogo = sys.argv[1]
    archivo_ventas = sys.argv[2]

    datos_catalogo = cargar_json(archivo_catalogo)
    datos_ventas = cargar_json(archivo_ventas)

    if datos_catalogo is None or datos_ventas is None:
        print("Los archivos tienen errores, no se puede continuar.")
        sys.exit(1)

    diccionario_precios = construir_diccionario_precios(
        datos_catalogo
    )

    total_ventas = calcular_total_ventas(
        datos_ventas,
        diccionario_precios
    )

    fin_tiempo = time.time()
    tiempo_ejecucion = fin_tiempo - inicio_tiempo

    resultado = (
        "\n========== RESULTADOS DE VENTAS ==========\n"
        f"Total general de ventas: ${total_ventas:,.2f}\n"
        f"Tiempo de ejecución: {tiempo_ejecucion:.6f} segundos\n"
    )

    print(resultado)
    guardar_resultados(resultado)


if __name__ == "__main__":
    main()
