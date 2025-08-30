from typing import Dict
def _s(txt: str) -> str:
    return str(txt).replace(":", "·")

class Ordenador():
    def OrdenadorNombre(lista):
        try:
            if len(lista) <= 1:
                return lista
            pivote = lista[0].nombre
            menores = [x for x in lista[1:] if x.nombre < pivote]
            iguales = [x for x in lista if x.nombre == pivote]
            mayores = [x for x in lista[1:] if x.nombre > pivote]
            return Ordenador.OrdenadorNombre(menores) + iguales + Ordenador.OrdenadorNombre(mayores)
        except ValueError:
            print("NOTIFICACION: AUN NO HAY PRODUCTOS INGRESADOS...")

    def OrdenadorPrecio(lista):

         try:
             if len(lista) <= 1:
                 return lista
             pivote = lista[0].precio
             menores = [x for x in lista[1:] if x.precio<pivote]
             iguales = [x for x in lista if x.precio==pivote]
             mayores = [x for x in lista[1:]if x.precio>pivote]
             return Ordenador.OrdenadorPrecio(menores) + iguales + Ordenador.OrdenadorPrecio(mayores)
         except ValueError:
             print("NOTIFICACION: AUN NO HAY PRODUCTOS INGRESADOS...")


    def OrdenadorStock(lista):
        try:
            if len(lista) <= 1:
                return lista
            pivote = lista[0].stock
            menores = [x for x in lista[1:] if x.stock < pivote]
            iguales = [x for x in lista if x.stock == pivote]
            mayores = [x for x in lista[1:] if x.stock > pivote]
            return Ordenador.OrdenadorStock(menores) + iguales + Ordenador.OrdenadorStock(mayores)

        except ValueError:
            print("NOTIFICACION: AUN NO HAY PRODUCTOS INGRESADOS...")

class Buscador():
    def __init__(self, registro):
        self.registro = registro

    def BuscadorCodigo(self,codigo):
        if not self.registro.productos:
            print("No hay productos ingresados...")
            return

        for producto in self.registro.productos.values():
            if producto.codigo == codigo:
                return producto
        return None

    def BuscadorNombre(self,nombre):
        if not self.registro.productos:
            print("No hay productos ingresados...")
            return []

        encontrados = []
        for producto in self.registro.productos.values():
            if producto.nombre == nombre:
                encontrados.append(producto)
        return encontrados

    def BuscadorCategoria(self,categoria):
        if not self.registro.productos:
            print("No hay productos ingresados...")
            return []

        encontradosC = []
        for producto in self.registro.productos.values():
            if producto.categoria == categoria:
                encontradosC.append(producto)
        return encontradosC

class Categoria:
    def __init__(self, id_categoria: str, nombre: str):
        self.id_categoria = id_categoria
        self.nombre = nombre

    def __str__(self):
        return f"[{self.id_categoria}] {self.nombre}"

class Producto:
    def __init__(self, id_producto: str, nombre: str, precio: float, id_categoria: str,
                 total_compras: int = 0, total_ventas: int = 0, stock: int = 0):
        self.id_producto = id_producto
        self.nombre = nombre
        self.precio = float(precio)
        self.id_categoria = id_categoria
        self.total_compras = int(total_compras)
        self.total_ventas = int(total_ventas)
        self.stock = int(stock)

    def mostrar_info_producto(self) -> str:
        return (f"Producto({self.id_producto}) | {self.nombre} | "
                f"Precio: {self.precio:.2f} | Categoría: {self.id_categoria} | "
                f"Stock: {self.stock}")


class CategoriasTXT:
    """Repo simple para categorías. Formato: id_categoria:nombre"""
    ARCHIVO = "categorias.txt"

    def __init__(self):
        self.categorias: Dict[str, Categoria] = {}

    def cargar(self):
        try:
            self.categorias.clear()
            with open(self.ARCHIVO, "r", encoding="utf-8") as f:
                for linea in f:
                    linea = linea.strip()
                    if not linea:
                        continue
                    try:
                        idc, nombre = linea.split(":")
                    except ValueError:
                        print(f"Aviso: línea inválida en {self.ARCHIVO}: {linea!r}")
                        continue
                    self.categorias[idc] = Categoria(idc, nombre)
            print(f"Categorías importadas desde {self.ARCHIVO}")
        except FileNotFoundError:
            print(f"No existe el archivo {self.ARCHIVO}, se creará al guardar.")

    def guardar(self):
        with open(self.ARCHIVO, "w", encoding="utf-8") as f:
            for idc, c in self.categorias.items():
                f.write(f"{_s(idc)}:{_s(c.nombre)}\n")


class ProductosTXT:
    """
    Repo para productos.
    Formato: id:nombre:precio:id_categoria:total_compras:total_ventas:stock
    """
    ARCHIVO = "producto.txt"  # cámbialo a "productos.txt" si deseas

    def __init__(self):
        self.productos: Dict[str, Producto] = {}

    def cargar(self):
        try:
            self.productos.clear()
            with open(self.ARCHIVO, "r", encoding="utf-8") as f:
                for linea in f:
                    linea = linea.strip()
                    if not linea:
                        continue
                    partes = linea.split(":")
                    if len(partes) != 7:
                        print(f"Aviso: línea inválida en {self.ARCHIVO}: {linea!r}")
                        continue
                    idp, nombre, precio, idc, tc, tv, stock = partes
                    try:
                        p = Producto(idp, nombre, float(precio), idc, int(tc), int(tv), int(stock))
                    except ValueError:
                        print(f"Aviso: conversión numérica falló en {self.ARCHIVO}: {linea!r}")
                        continue
                    self.productos[idp] = p
            print(f"Productos importados desde {self.ARCHIVO}")
        except FileNotFoundError:
            print(f"No existe el archivo {self.ARCHIVO}, se creará al guardar.")

    def guardar(self):
        with open(self.ARCHIVO, "w", encoding="utf-8") as f:
            for idp, p in self.productos.items():
                f.write(
                    f"{_s(p.id_producto)}:{_s(p.nombre)}:{p.precio}:{_s(p.id_categoria)}:"
                    f"{p.total_compras}:{p.total_ventas}:{p.stock}\n"
                )


class Cliente:
    def __init__(self, nit, nombre, direccion, telefono, correo):
        self.nit = nit
        self.nombre = nombre
        self.direccion = direccion
        self.telefono = telefono
        self.correo = correo

    def mostrar_info_cliente(self):
        return f"Nit: {self.nit} | Nombre: {self.nombre} | Direccion: {self.direccion}"


class Proveedor:
    def __init__(self, nit, nombre, direccion, telefono, correo, empresa):
        self.nit = nit
        self.nombre = nombre
        self.direccion = direccion
        self.telefono = telefono
        self.correo = correo
        self.empresa = empresa

    def mostrar_info_proveedor(self):
        return f"NIT: {self.nit} | Proveedor: {self.nombre} | Empresa: {self.empresa}"


class Empleado:
    def __init__(self, id_empleado, nombre, direccion, telefono, correo, puesto):
        self.id_empleado = id_empleado
        self.nombre = nombre
        self.direccion = direccion
        self.telefono = telefono
        self.correo = correo
        self.puesto = puesto

    def mostrar_info_empleado(self):
        return f"Empleado: {self.nombre} | Puesto: {self.puesto}"


class Compras:
    def __init__(self, id_compra, fecha_ingreso, id_empleado, nit_proveedor, total):
        self.id_compra = id_compra
        self.fecha_ingreso = fecha_ingreso
        self.id_empleado = id_empleado
        self.nit_proveedor = nit_proveedor
        self.total = total

    def mostrar_info_compras(self):
        return f"Compra {self.id_compra} | Fecha: {self.fecha_ingreso} | Total: {self.total}"


class DetalleCompra:
    def __init__(self, id_detalle_compra, id_compra, cantidad, id_producto, subtotal, fecha_caducidad):
        self.id_detalle_compra = id_detalle_compra
        self.id_compra = id_compra
        self.cantidad = cantidad
        self.id_producto = id_producto
        self.subtotal = subtotal
        self.fecha_caducidad = fecha_caducidad

    def mostrar_info_det_compra(self):
        return f"DetalleCompra {self.id_detalle_compra} | Producto: {self.id_producto} | Cant: {self.cantidad} | Caduca: {self.fecha_caducidad}"


class Ventas:
    def __init__(self, id_venta, fecha_venta, id_empleado, nit_cliente, total):
        self.id_venta = id_venta
        self.fecha_venta = fecha_venta
        self.id_empleado = id_empleado
        self.nit_cliente = nit_cliente
        self.total = total

    def mostrar_info_ventas(self):
        return f"Venta {self.id_venta} | Fecha: {self.fecha_venta} | Total: {self.total}"


class DetalleVenta:
    def __init__(self, id_detalle_venta, id_venta, cantidad, id_producto, subtotal, stock):
        self.id_detalle_venta = id_detalle_venta
        self.id_venta = id_venta
        self.cantidad = cantidad
        self.id_producto = id_producto
        self.subtotal = subtotal
        self.stock = stock

    def mostrar_info_det_venta(self):
        return f"DetalleVenta {self.id_detalle_venta} | Producto: {self.id_producto} | Cant: {self.cantidad} | Subtotal: {self.subtotal}"


class RegistrarCategorias:
    """Caso de uso para registrar una nueva categoría y persistirla de inmediato."""
    def __init__(self, repo: CategoriasTXT):
        self.repo = repo

    def ejecutar(self):
        while True:
            idc = input("Ingrese ID de la Categoría: ").strip()
            if not idc:
                print("Error: El ID no puede estar vacío.\n"); continue
            if idc in self.repo.categorias:
                print(f"Error: El ID '{idc}' ya está registrado.\n"); continue
            break

        while True:
            nombre = input("Ingrese nombre de la Categoría: ").strip()
            if not nombre:
                print("Error: El nombre no puede estar vacío.\n"); continue
            break

        self.repo.categorias[idc] = Categoria(idc, nombre)
        self.repo.guardar()
        print(f"\nCategoría '{nombre}' registrada y guardada con éxito.\n")


class RegistrarProducto:
    """Caso de uso para registrar un nuevo producto y persistir de inmediato."""
    def __init__(self, repo: ProductosTXT, categorias: Dict[str, Categoria]):
        self.repo = repo
        self.categorias = categorias

    def ejecutar(self):
        # ID
        while True:
            idp = input("Ingrese código del Producto: ").strip()
            if not idp:
                print("Error: El código no puede estar vacío.\n"); continue
            if idp in self.repo.productos:
                print(f"Error: El código '{idp}' ya está registrado.\n"); continue
            break

        # Nombre
        while True:
            nombre = input("Ingrese nombre del Producto: ").strip()
            if not nombre:
                print("Error: El nombre no puede estar vacío.\n"); continue
            break

        # Precio
        while True:
            txt = input("Ingrese precio: ").strip()
            if not txt:
                print("Error: El precio no puede estar vacío.\n"); continue
            try:
                precio = float(txt)
                if precio <= 0:
                    print("Error: El precio debe ser mayor que 0.\n"); continue
                break
            except ValueError:
                print("Error: Debe ingresar un número válido.\n")

        # Categoría
        if not self.categorias:
            print("No hay categorías registradas. Agregue una primero.\n")
            return

        categorias_lista = list(self.categorias.values())
        while True:
            print("\nCategorías disponibles:")
            for i, cat in enumerate(categorias_lista, start=1):
                print(f"{i}. {cat}")
            opcion = input("Seleccione el número de la Categoría: ").strip()
            if not opcion.isdigit():
                print("Error: debe ingresar un número.\n"); continue
            idx = int(opcion)
            if idx < 1 or idx > len(categorias_lista):
                print("Error: opción fuera de rango.\n"); continue
            idc = categorias_lista[idx - 1].id_categoria
            break

        # Stock
        while True:
            txt = input("Ingrese stock inicial: ").strip()
            if not txt:
                print("Error: El stock no puede estar vacío.\n"); continue
            try:
                stock = int(txt)
                if stock < 0:
                    print("Error: El stock no puede ser negativo.\n"); continue
                break
            except ValueError:
                print("Error: Debe ingresar un entero válido.\n")

        # Guardar en repo y persistir
        self.repo.productos[idp] = Producto(idp, nombre, precio, idc, stock=stock)
        self.repo.guardar()

        print("\nProducto registrado y guardado con éxito")
        print(self.repo.productos[idp].mostrar_info_producto(), "\n")


class RegistrarCliente:
    def __init__(self):
        # Diccionario con clave = NIT, valor = objeto Cliente
        self.clientes = {}

    def agregar_cliente(self):
        while True:
            nit = input("Ingrese NIT del Cliente: ").strip()
            if not nit:
                print("Error: El NIT no puede estar vacío.\n")
                continue
            if nit in self.clientes:
                print(f"Error: El NIT '{nit}' ya está registrado.\n")
                continue
            break

        while True:
            nombre = input("Ingrese nombre del Cliente: ").strip()
            if not nombre:
                print("Error: El nombre no puede estar vacío.\n")
                continue
            break

        while True:
            direccion = input("Ingrese dirección del Cliente: ").strip()
            if not direccion:
                print("Error: La dirección no puede estar vacía.\n")
                continue
            break

        while True:
            telefono = input("Ingrese teléfono del Cliente: ").strip()
            if not telefono:
                print("Error: El teléfono no puede estar vacío.\n")
                continue
            if not telefono.isdigit():
                print("Error: El teléfono debe contener solo números.\n")
                continue
            break

        while True:
            correo = input("Ingrese correo del Cliente: ").strip()
            if not correo:
                print("Error: El correo no puede estar vacío.\n")
                continue
            if "@" not in correo or "." not in correo:
                print("Error: El correo debe contener '@' y '.'.\n")
                continue
            break

        self.clientes[nit] = Cliente(nit, nombre, direccion, telefono, correo)

        info_actual = self.clientes[nit]
        print("\nCliente registrado con éxito")
        print("Información Actual")
        print(info_actual.mostrar_info_cliente(), "\n")

    def listar_clientes(self):
        if not self.clientes:
            print("No hay clientes registrados.\n")
            return
        print("\nClientes registrados:")
        for cliente in self.clientes.values():
            print(cliente.mostrar_info_cliente())


class RegistrarProveedor:
    def __init__(self):
        self.proveedores = {}

    def agregar_proveedor(self):
        while True:
            nit = input("Ingrese NIT del Proveedor: ").strip()
            if not nit:
                print("Error: El NIT no puede estar vacío.\n")
                continue
            if nit in self.proveedores:
                print(f"Error: El NIT '{nit}' ya está registrado.\n")
                continue
            break

        while True:
            nombre = input("Ingrese nombre del Proveedor: ").strip()
            if not nombre:
                print("Error: El nombre no puede estar vacío.\n")
                continue
            break

        while True:
            empresa = input("Ingrese nombre de la Empresa: ").strip()
            if not empresa:
                print("Error: La empresa no puede estar vacía.\n")
                continue
            break

        while True:
            direccion = input("Ingrese dirección del Proveedor: ").strip()
            if not direccion:
                print("Error: La dirección no puede estar vacía.\n")
                continue
            break

        while True:
            telefono = input("Ingrese teléfono del Proveedor: ").strip()
            if not telefono:
                print("Error: El teléfono no puede estar vacío.\n")
                continue
            if not telefono.isdigit():
                print("Error: El teléfono debe contener solo números.\n")
                continue
            break

        while True:
            correo = input("Ingrese correo del Proveedor: ").strip()
            if not correo:
                print("Error: El correo no puede estar vacío.\n")
                continue
            if "@" not in correo or "." not in correo:
                print("Error: El correo debe contener '@' y '.'.\n")
                continue
            break

        self.proveedores[nit] = Proveedor(nit, nombre, direccion, telefono, correo, empresa)

        info_actual = self.proveedores[nit]
        print("\nProveedor registrado con éxito")
        print("Información Actual")
        print(info_actual.mostrar_info_proveedor(), "\n")

    def listar_proveedores(self):
        if not self.proveedores:
            print("No hay proveedores registrados.\n")
            return
        print("\nProveedores registrados:")
        for p in self.proveedores.values():
            print(p.mostrar_info_proveedor())

class RegistrarEmpleado:
    def __init__(self):
        self.empleados = {}

    def agregar_empleado(self):
        # ID (no vacío y único)
        while True:
            id_emp = input("Ingrese ID del Empleado: ").strip()
            if not id_emp:
                print("Error: El ID no puede estar vacío.\n")
                continue
            if id_emp in self.empleados:
                print(f"Error: El ID '{id_emp}' ya está registrado.\n")
                continue
            break

        while True:
            nombre = input("Ingrese nombre del Empleado: ").strip()
            if not nombre:
                print("Error: El nombre no puede estar vacío.\n")
                continue
            break

        while True:
            direccion = input("Ingrese dirección del Empleado: ").strip()
            if not direccion:
                print("Error: La dirección no puede estar vacía.\n")
                continue
            break

        while True:
            telefono = input("Ingrese teléfono del Empleado: ").strip()
            if not telefono:
                print("Error: El teléfono no puede estar vacío.\n")
                continue
            if not telefono.isdigit():
                print("Error: El teléfono debe contener solo números.\n")
                continue
            break

        while True:
            correo = input("Ingrese correo del Empleado: ").strip()
            if not correo:
                print("Error: El correo no puede estar vacío.\n")
                continue
            if "@" not in correo or "." not in correo:
                print("Error: El correo debe contener '@' y '.'.\n")
                continue
            break

        while True:
            puesto = input("Ingrese puesto del Empleado: ").strip()
            if not puesto:
                print("Error: El puesto no puede estar vacío.\n")
                continue
            break

        self.empleados[id_emp] = Empleado(id_emp, nombre, direccion, telefono, correo, puesto)

        info_actual = self.empleados[id_emp]
        print("\nEmpleado registrado con éxito")
        print("Información Actual")
        print(info_actual.mostrar_info_empleado(), "\n")

    def listar_empleados(self):
        if not self.empleados:
            print("No hay empleados registrados.\n")
            return
        print("\nEmpleados registrados:")
        for e in self.empleados.values():
            print(e.mostrar_info_empleado())


class ActualizarProducto:
    """Caso de uso para actualizar un producto existente y persistir cambios."""
    def __init__(self, repo: ProductosTXT, categorias: Dict[str, Categoria]):
        self.repo = repo
        self.categorias = categorias

    def ejecutar(self):
        if not self.repo.productos:
            print("No hay productos registrados.\n")
            return

        # Elegir producto
        while True:
            codigo = input("Ingrese código del Producto a actualizar: ").strip()
            if not codigo:
                print("Error: El código no puede estar vacío.\n"); continue
            if codigo not in self.repo.productos:
                print(f"Error: No existe un producto con código '{codigo}'.\n"); continue
            break

        p = self.repo.productos[codigo]
        print("\nInformación actual:")
        print(p.mostrar_info_producto())

        # Nuevo nombre
        while True:
            nuevo_nombre = input(f"Nuevo nombre [{p.nombre}]: ").strip()
            if nuevo_nombre == "":
                nuevo_nombre = p.nombre
            if not nuevo_nombre:
                print("Error: El nombre no puede quedar vacío.\n"); continue
            break

        # Nuevo precio
        while True:
            txt = input(f"Nuevo precio [{p.precio}]: ").strip()
            if txt == "":
                nuevo_precio = p.precio
                break
            try:
                nuevo_precio = float(txt)
                if nuevo_precio <= 0:
                    print("Error: El precio debe ser mayor que 0.\n"); continue
                break
            except ValueError:
                print("Error: Debe ingresar un número válido (ej. 19.99).\n")

        # Nueva categoría (Enter mantiene)
        categorias_lista = list(self.categorias.values())
        if categorias_lista:
            while True:
                print("\nCategorías disponibles:")
                for i, cat in enumerate(categorias_lista, start=1):
                    print(f"{i}. {cat}")
                op = input(f"Seleccione nueva Categoría (Enter para mantener '{p.id_categoria}'): ").strip()
                if op == "":
                    nuevo_idc = p.id_categoria
                    break
                if not op.isdigit():
                    print("Error: Debe ingresar un número.\n"); continue
                idx = int(op)
                if idx < 1 or idx > len(categorias_lista):
                    print("Error: Opción fuera de rango.\n"); continue
                nuevo_idc = categorias_lista[idx - 1].id_categoria
                break
        else:
            nuevo_idc = p.id_categoria

        # Nuevo stock
        while True:
            txt = input(f"Nuevo stock [{p.stock}]: ").strip()
            if txt == "":
                nuevo_stock = p.stock
                break
            try:
                nuevo_stock = int(txt)
                if nuevo_stock < 0:
                    print("Error: El stock no puede ser negativo.\n"); continue
                break
            except ValueError:
                print("Error: Debe ingresar un entero válido (ej. 10).\n")

        # Aplicar cambios y persistir
        p.nombre = nuevo_nombre
        p.precio = nuevo_precio
        p.id_categoria = nuevo_idc
        p.stock = nuevo_stock
        self.repo.guardar()

        print("\nProducto actualizado y guardado.")
        print(p.mostrar_info_producto(), "\n")

class EliminarProducto:
    """Caso de uso para eliminar un producto y persistir el cambio."""
    def __init__(self, repo: ProductosTXT):
        self.repo = repo

    def ejecutar(self):
        if not self.repo.productos:
            print("No hay productos registrados.\n")
            return

        # Elegir producto
        while True:
            codigo = input("Ingrese código del Producto a eliminar: ").strip()
            if not codigo:
                print("Error: El código no puede estar vacío.\n"); continue
            if codigo not in self.repo.productos:
                print(f"Error: No existe un producto con código '{codigo}'.\n"); continue
            break

        print("\nInformación del producto a eliminar:")
        print(self.repo.productos[codigo].mostrar_info_producto())

        # Confirmación
        while True:
            conf = input("¿Seguro que desea eliminarlo? (S/N): ").strip().upper()
            if conf in ("S", "N"):
                break
            print("Error: Debe responder 'S' o 'N'.\n")

        if conf == "N":
            print("Operación cancelada.\n")
            return

        eliminado = self.repo.productos.pop(codigo)
        self.repo.guardar()

        print("\nProducto eliminado y cambios guardados:")
        print(eliminado.mostrar_info_producto(), "\n")

class ListarProductos:
    def __init__(self, repo: ProductosTXT):
        self.repo = repo

    def ejecutar(self):
        if not self.repo.productos:
            print("No hay productos registrados.\n")
            return
        print("\nProductos registrados:")
        for p in self.repo.productos.values():
            print(p.mostrar_info_producto())


def _pausa():
    input("\nPresione Enter para continuar...")

def main():
    # Carga automática al iniciar
    cat_repo = CategoriasTXT()
    cat_repo.cargar()

    prod_repo = ProductosTXT()
    prod_repo.cargar()

    while True:
        print("\n===== MENÚ PRODUCTOS & CATEGORÍAS =====")
        print("1. Registrar producto")
        print("2. Listar productos")
        print("3. Actualizar producto")
        print("4. Eliminar producto")
        print("5. Registrar categoría")
        print("6. Listar categorías")
        print("0. Salir")

        op = input("Seleccione una opción: ").strip()
        if op == "1":
            RegistrarProducto(prod_repo, cat_repo.categorias).ejecutar(); _pausa()
        elif op == "2":
            ListarProductos(prod_repo).ejecutar(); _pausa()
        elif op == "3":
            ActualizarProducto(prod_repo, cat_repo.categorias).ejecutar(); _pausa()
        elif op == "4":
            EliminarProducto(prod_repo).ejecutar(); _pausa()
        elif op == "5":
            RegistrarCategorias(cat_repo).ejecutar(); _pausa()
        elif op == "6":
            if not cat_repo.categorias:
                print("No hay categorías."); _pausa(); continue
            print("\nCategorías registradas:")
            for c in cat_repo.categorias.values():
                print(c)
            _pausa()
        elif op == "0":
            print("¡Hasta luego!"); break
        else:
            print("Opción inválida.")

if __name__ == "__main__":
    main()