from modelos.producto import Producto
from modelos.usuario import Usuario
from servicios.restaurante import Restaurante

def ejecutar_menu() -> None:
    restaurante = Restaurante()

    # TUPLA: Información estable del sistema
    opciones_menu: tuple = (
        "1. Registrar producto",
        "2. Buscar producto",
        "3. Actualizar producto",
        "4. Eliminar producto",
        "5. Listar productos",
        "6. Registrar usuario",
        "7. Listar usuarios",
        "8. Mostrar categorías",
        "9. Salir"
    )

    while True:
        print("\n========================================")
        print("        SISTEMA DE RESTAURANTE")
        print("========================================")
        for opcion in opciones_menu:
            print(opcion)
        print("----------------------------------------")

        try:
            seleccion = int(input("Seleccione una opción: "))
        except ValueError:
            print("❌ Error: Debe ingresar un número válido.")
            continue

        # DICCIONARIO: Relación clave -> función
        acciones = {
            1: lambda: registrar_prod_ui(restaurante),
            2: lambda: buscar_prod_ui(restaurante),
            3: lambda: actualizar_prod_ui(restaurante),
            4: lambda: eliminar_prod_ui(restaurante),
            5: lambda: listar_prod_ui(restaurante),
            6: lambda: registrar_usu_ui(restaurante),
            7: lambda: listar_usu_ui(restaurante),
            8: lambda: mostrar_categorias_ui(restaurante),
            9: lambda: print("¡Gracias por usar el sistema!")
        }

        if seleccion in acciones:
            acciones[seleccion]()
            if seleccion == 9:
                break
        else:
            print("❌ Opción no válida. Intente de nuevo.")

def registrar_prod_ui(restaurante: Restaurante) -> None:
    print("\n--- Registrar Producto ---")
    codigo = input("Ingrese código: ").strip()
    nombre = input("Ingrese nombre: ").strip()
    categoria = input("Ingrese categoría: ").strip()
    try:
        precio = float(input("Ingrese precio: "))
    except ValueError:
        print("❌ Precio inválido.")
        return

    nuevo_producto = Producto(codigo, nombre, categoria, precio)
    if restaurante.registrar_producto(nuevo_producto):
        print("✅ Producto registrado exitosamente.")
    else:
        print("❌ Error: Ya existe un producto con ese código.")

def buscar_prod_ui(restaurante: Restaurante) -> None:
    print("\n--- Buscar Producto ---")
    codigo = input("Ingrese código a buscar: ").strip()
    producto = restaurante.buscar_producto(codigo)
    if producto:
        print(f"Encontrado -> {producto}")
    else:
        print("❌ Producto no encontrado.")

def actualizar_prod_ui(restaurante: Restaurante) -> None:
    print("\n--- Actualizar Producto ---")
    codigo = input("Ingrese código del producto a actualizar: ").strip()
    producto = restaurante.buscar_producto(codigo)
    if not producto:
        print("❌ Producto no encontrado.")
        return

    nombre = input(f"Nuevo nombre [{producto.nombre}]: ").strip() or producto.nombre
    categoria = input(f"Nueva categoría [{producto.categoria}]: ").strip() or producto.categoria
    try:
        precio_input = input(f"Nuevo precio [{producto.precio}]: ").strip()
        precio = float(precio_input) if precio_input else producto.precio
    except ValueError:
        print("❌ Precio inválido.")
        return

    if restaurante.actualizar_producto(codigo, nombre, categoria, precio):
        print("✅ Producto actualizado correctamente.")
    else:
        print("❌ No se pudo actualizar el producto.")

def eliminar_prod_ui(restaurante: Restaurante) -> None:
    print("\n--- Eliminar Producto ---")
    codigo = input("Ingrese código del producto a eliminar: ").strip()
    if restaurante.eliminar_producto(codigo):
        print("✅ Producto eliminado con éxito.")
    else:
        print("❌ Producto no encontrado.")

def listar_prod_ui(restaurante: Restaurante) -> None:
    print("\n--- Lista de Productos ---")
    productos = restaurante.listar_productos()
    if not productos:
        print("No hay productos registrados.")
    for p in productos:
        print(p)

def registrar_usu_ui(restaurante: Restaurante) -> None:
    print("\n--- Registrar Usuario ---")
    identificacion = input("Ingrese identificación: ").strip()
    nombre = input("Ingrese nombre: ").strip()
    correo = input("Ingrese correo: ").strip()

    nuevo_usuario = Usuario(identificacion, nombre, correo)
    if restaurante.registrar_usuario(nuevo_usuario):
        print("✅ Usuario registrado exitosamente.")
    else:
        print("❌ Error: Ya existe un usuario con esa identificación.")

def listar_usu_ui(restaurante: Restaurante) -> None:
    print("\n--- Lista de Usuarios ---")
    usuarios = restaurante.listar_usuarios()
    if not usuarios:
        print("No hay usuarios registrados.")
    for u in usuarios:
        print(u)

def mostrar_categorias_ui(restaurante: Restaurante) -> None:
    print("\n--- Categorías Únicas (Usando Set) ---")
    categorias = restaurante.obtener_categorias_unicas()
    if not categorias:
        print("No hay categorías registradas.")
    else:
        for cat in categorias:
            print(f"- {cat}")

if __name__ == "__main__":
    ejecutar_menu()