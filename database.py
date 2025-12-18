import sqlite3

# ######################################
# Conexión y creación
# ######################################

def conexion():
    con = sqlite3.connect("productosdb.db")
    return con

def crear_tabla():
    con = conexion()
    cursor = con.cursor()
    
    sql = """CREATE TABLE productos
             (id INTEGER PRIMARY KEY AUTOINCREMENT,
             producto varchar(20) NOT NULL,
             precio real,
             stock real)
    """
    cursor.execute(sql)
    con.commit()

try:
    conexion()
    crear_tabla()
except:
    print("Hay un error")


# ######################################
# Rutinas
# ######################################

def alta(producto, precio, stock, tree):
 
    print(producto, precio, stock)
    con=conexion()
    cursor=con.cursor()
    data=(producto, precio, stock)
    sql="INSERT INTO productos(producto, precio, stock) VALUES(?, ?, ?)"
    cursor.execute(sql, data)
    con.commit()
    
    return "Se ingresaron los datos correctamente." 



def buscar(): pass