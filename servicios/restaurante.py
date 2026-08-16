from typing import List, Set
from modelos.producto import Producto
from modelos.usuario import Usuario

class Restaurante:
    def __init__(self) -> None:
        # LISTAS para administrar colecciones dinámicas
        self.productos: List[Producto] = []
        self.usuarios: List[Usuario] = []

    # --- OPERACIONES DE PRODUCTOS ---
    def registrar_producto(self, producto: Producto) -> bool:
        for p in self.productos:
            if p.codigo == producto.codigo:
                return False
        self.productos.append(producto)
        return True

    def buscar_producto(self, codigo: str) -> Producto | None:
        for p in self.productos:
            if p.codigo == codigo:
                return p
        return None

    def actualizar_producto(self, codigo: str, nuevo_nombre: str, nueva_categoria: str, nuevo_precio: float) -> bool:
        producto = self.buscar_producto(codigo)
        if producto:
            producto.nombre = nuevo_nombre
            producto.categoria = nueva_categoria
            producto.precio = nuevo_precio
            return True
        return False

    def eliminar_producto(self, codigo: str) -> bool:
        producto = self.buscar_producto(codigo)
        if producto:
            self.productos.remove(producto)
            return True
        return False

    def listar_productos(self) -> List[Producto]:
        return self.productos

    # --- OPERACIONES DE USUARIOS ---
    def registrar_usuario(self, usuario: Usuario) -> bool:
        for u in self.usuarios:
            if u.identificacion == usuario.identificacion:
                return False
        self.usuarios.append(usuario)
        return True

    def listar_usuarios(self) -> List[Usuario]:
        return self.usuarios

    # --- CONJUNTO (SET) PARA CATEGORÍAS ÚNICAS ---
    def obtener_categorias_unicas(self) -> Set[str]:
        categorias: Set[str] = set()
        for p in self.productos:
            categorias.add(p.categoria)
        return categorias