# ######################################
# Importaciones
# ######################################
import sqlite3



# ######################################
# Conexión y creación
# ######################################
def conexion():
    """
    Establece y retorna una conexión a la base de datos SQLite.

    Retorna:
    - sqlite3.Connection: objeto de conexión a la base de datos
    """
    con = sqlite3.connect("productosdb.db")
    return con

def crear_tabla():
    """
    Crea la tabla 'productos' en la base de datos si no existe.

    La tabla contiene:
    - id: clave primaria autoincremental
    - producto: nombre del producto (único)
    - precio: precio del producto
    - stock: cantidad disponible

    Retorna:
    - None
    """
    con = conexion()
    cursor = con.cursor()

    sql = """
    CREATE TABLE IF NOT EXISTS productos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        producto TEXT NOT NULL UNIQUE,
        precio REAL,
        stock REAL
    )
    """
    cursor.execute(sql)
    con.commit()

# Intento de conexión y creación de tabla
try:
    conexion()
    crear_tabla()
except:
    print("Tabla existente o error de creación.")


# ######################################
# Rutinas
# ######################################
def alta(producto, precio, stock):
    """
    Inserta un nuevo producto en la base de datos.

    Parámetros:
    - producto (str): nombre del producto
    - precio (float): precio del producto
    - stock (float): cantidad disponible

    Retorna:
    - bool: True si el producto se agregó correctamente,
            False si el producto ya existe
    """
    try:
        con = conexion()
        cursor = con.cursor()
        cursor.execute(
            "INSERT INTO productos(producto, precio, stock) VALUES(?, ?, ?)",
            (producto, precio, stock)
        )
        con.commit()
        return True

    except sqlite3.IntegrityError:
        return False

def eliminar(producto):
    """
    Elimina un producto de la base de datos según su nombre.

    Parámetros:
    - producto (str): nombre del producto a eliminar

    Retorna:
    - None
    """
    con = conexion()
    cursor = con.cursor()
    cursor.execute("DELETE FROM productos WHERE producto = ?", (producto,))
    con.commit()

def modificar(producto_buscar, nuevo_producto, precio, stock):
    """
    Modifica los datos de un producto existente sin alterar su id.

    Parámetros:
    - producto_buscar (str): nombre del producto a modificar
    - nuevo_producto (str): nuevo nombre del producto
    - precio (float): nuevo precio
    - stock (float): nuevo stock

    Retorna:
    - None
    """
    con = conexion()
    cursor = con.cursor()
    cursor.execute(
        "UPDATE productos SET producto = ?, precio = ?, stock = ? WHERE producto = ?",
        (nuevo_producto, precio, stock, producto_buscar)
    )
    con.commit()

def buscador(producto):
    """
    Busca productos en la base de datos.

    Si se recibe un nombre, realiza una búsqueda parcial.
    Si no se recibe ningún valor, retorna todos los productos.

    Parámetros:
    - producto (str): nombre o parte del nombre del producto

    Retorna:
    - list: lista de tuplas con los registros encontrados
    """
    con = conexion()
    cursor = con.cursor()

    if producto:
        cursor.execute(
            "SELECT * FROM productos WHERE producto LIKE ? ORDER BY id ASC",
            (f"%{producto}%",)
        )
    else:
        cursor.execute("SELECT * FROM productos ORDER BY id ASC")

    return cursor.fetchall()