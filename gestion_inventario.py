# Importamos las librerías necesarias
# 'csv' para trabajar con archivos CSV (nuestra base de datos simple)
# 'os' para interactuar con el sistema operativo, en este caso, para verificar si el archivo ya existe
import csv
import os

# --- ELEMENTO DESTACABLE: Modularidad a través de Funciones ---
# Cada bloque de lógica está separado en su propia función para que el código
# sea más organizado, legible y fácil de mantener.

def mostrar_menu():
    """
    Función que imprime el menú principal en la consola.
    No recibe parámetros ni retorna nada, solo muestra texto.
    """
    print("\n========================================")
    print("| BIENVENIDO A LA GESTIÓN DE INVENTARIO |")
    print("|           NÉBULA STORE              |")
    print("========================================")
    print("\nMenú Principal:")
    print("1. Registrar Nuevo Componente")
    print("2. Ver Inventario Completo")
    print("3. Salir")

def validar_numero(mensaje_solicitud, tipo='float'):
    """
    Función para solicitar un número al usuario y asegurarse de que es válido.
    Esto evita que el programa se caiga si el usuario ingresa texto.

    --- ELEMENTO DESTACABLE: Validación de Entradas y Manejo de Excepciones ---
    Usamos un bucle 'while' y un bloque 'try-except' para manejar el error 'ValueError'
    que ocurre si el usuario escribe texto en lugar de un número.
    """
    while True:
        try:
            entrada = input(mensaje_solicitud)
            if tipo == 'int':
                return int(entrada)
            else:
                return float(entrada)
        except ValueError:
            print(f">>> Error: El valor debe ser un número válido. Intente de nuevo.")


def registrar_componente():
    """
    Función principal para el registro de un nuevo componente.
    Solicita todos los datos al usuario y los guarda.
    """
    print("\n--- REGISTRO DE NUEVO COMPONENTE ---")

    # Solicitud de datos de texto (con validación de que no estén vacíos)
    nombre = ""
    while not nombre:
        nombre = input("Ingrese el nombre del componente: ").strip()
        if not nombre:
            print(">>> Error: El nombre no puede estar vacío.")

    sku = ""
    while not sku:
        sku = input("Ingrese el SKU del producto: ").strip()
        if not sku:
            print(">>> Error: El SKU no puede estar vacío.")

    # Solicitud de datos numéricos usando nuestra función de validación
    cantidad = validar_numero("Ingrese la cantidad de unidades: ", 'int')
    precio_compra = validar_numero("Ingrese el precio de compra (S/): ", 'float')
    precio_venta = validar_numero("Ingrese el precio de venta (S/): ", 'float')

    proveedor = ""
    while not proveedor:
        proveedor = input("Ingrese el nombre del proveedor: ").strip()
        if not proveedor:
            print(">>> Error: El proveedor no puede estar vacío.")

    fecha_ingreso = input("Ingrese la fecha de ingreso (DD/MM/AAAA): ").strip()

    # Guardamos los datos recolectados en una lista
    nuevo_componente = [nombre, sku, cantidad, precio_compra, precio_venta, proveedor, fecha_ingreso]

    # Llamamos a la función para guardar en el archivo
    guardar_en_csv(nuevo_componente)
    print("\n¡Componente registrado en el sistema con éxito!")


def guardar_en_csv(componente):
    """
    Función que se encarga de escribir los datos en el archivo 'inventario.csv'.

    --- ELEMENTO DESTACABLE: Persistencia de Datos con Archivos CSV ---
    Aquí manejamos la lógica para abrir el archivo en modo 'append' ('a') para añadir
    nuevas líneas sin borrar las existentes.
    """
    nombre_archivo = 'inventario.csv'
    # Definimos la cabecera (los títulos de las columnas)
    cabecera = ['Nombre', 'SKU', 'Cantidad', 'Precio Compra', 'Precio Venta', 'Proveedor', 'Fecha Ingreso']

    # Verificamos si el archivo no existe para escribir la cabecera primero
    archivo_existe = os.path.exists(nombre_archivo)

    # El comando 'with open(...)' es la forma recomendada de manejar archivos,
    # ya que se asegura de cerrarlo automáticamente al finalizar.
    with open(nombre_archivo, mode='a', newline='', encoding='utf-8') as archivo_csv:
        # Creamos un objeto 'writer' que nos facilitará escribir en formato CSV
        writer = csv.writer(archivo_csv)

        # Si el archivo no existía, escribimos la cabecera
        if not archivo_existe:
            writer.writerow(cabecera)

        # Escribimos la fila con los datos del nuevo componente
        writer.writerow(componente)

def ver_inventario():
    """
    Función para leer y mostrar todo el contenido del archivo 'inventario.csv'.
    """
    print("\n--- INVENTARIO COMPLETO DE NÉBULA STORE ---")
    nombre_archivo = 'inventario.csv'

    try:
        with open(nombre_archivo, mode='r', newline='', encoding='utf-8') as archivo_csv:
            reader = csv.reader(archivo_csv)
            # Imprimimos cada fila del archivo de forma legible
            for i, fila in enumerate(reader):
                if i == 0: # Imprime la cabecera de forma destacada
                    print(f"\n{' | '.join(fila)}")
                    print("-" * 80)
                else:
                    print(f"{fila[0]:<30} | {fila[1]:<15} | {fila[2]:<10} | {fila[3]:<15} | {fila[4]:<15} | {fila[5]:<15} | {fila[6]}")
    except FileNotFoundError:
        print("\nEl inventario está vacío. Aún no se han registrado componentes.")


def main():
    """
    Función principal que ejecuta el programa.
    Contiene el bucle principal del menú.

    --- ELEMENTO DESTACABLE: Bucles para la Interacción Continua ---
    Este bucle 'while True' mantiene el programa corriendo y mostrando el menú
    hasta que el usuario decida explícitamente salir con la opción '3'.
    """
    while True:
        mostrar_menu()
        opcion = input("Por favor, ingrese una opción: ")

        if opcion == '1':
            # Bucle para permitir el registro de múltiples componentes
            while True:
                registrar_componente()
                continuar = input("\n¿Desea registrar otro componente? (S/N): ").lower()
                if continuar != 's':
                    break
        elif opcion == '2':
            ver_inventario()
        elif opcion == '3':
            print("\nGracias por usar el sistema de Nébula Store. ¡Hasta pronto!")
            break
        else:
            print("\n>>> Opción no válida. Por favor, intente de nuevo.")

# --- Punto de entrada del programa ---
# Esta es una buena práctica en Python. El código dentro de este 'if' solo se
# ejecutará cuando el archivo se corra directamente.
if __name__ == "__main__":
    main()