# ######################################
# Importaciones
# ######################################
from tkinter import Label, Entry, Tk, StringVar, DoubleVar, W, E, Button
from tkinter.messagebox import *
from tkinter import ttk
from database import *
import re


# ######################################
# Funciones auxiliares
# ######################################
def funcion_añadir(producto, precio_var, stock, tree):
    """
    Valida los datos ingresados, solicita confirmación al usuario y
    agrega un nuevo producto a la base de datos.

    Parámetros:
    - producto (StringVar): nombre del producto
    - precio_var (DoubleVar): precio del producto
    - stock (DoubleVar): cantidad en stock
    - tree (ttk.Treeview): tabla donde se muestran los productos

    Retorna:
    - None
    """
    precio_texto = entry_precio.get()

    if not validar_precio(precio_texto):
        return

    if not askyesno(
        "Confirmar alta",
        f"¿Desea agregar el producto '{producto.get()}' con precio {precio_texto}?"
    ):
        showinfo("Cancelado", "La operación fue cancelada")
        return

    try:
        alta(producto.get(), float(precio_texto), stock.get())
        actualizar_treeview(tree)

        producto.set("")
        precio_var.set(0.0)
        stock.set(0.0)

    except Exception as e:
        showerror("Error", f"No se pudo agregar el producto.\nDetalle: {e}")


def funcion_eliminar(tree):
    """
    Elimina un producto seleccionado del Treeview y de la base de datos,
    solicitando confirmación previa al usuario.

    Parámetros:
    - tree (ttk.Treeview): tabla de productos

    Retorna:
    - None
    """
    seleccionado = tree.focus()

    if not seleccionado:
        showwarning("Atención", "Seleccione un producto para eliminar")
        return

    valores = tree.item(seleccionado, "values")
    producto = valores[1]

    if not askyesno(
        "Confirmar eliminación",
        f"¿Está seguro que desea eliminar el producto '{producto}'?"
    ):
        showinfo("Cancelado", "La eliminación fue cancelada")
        return

    eliminar(producto)
    actualizar_treeview(tree)


def funcion_modificar(producto, precio, stock, tree):
    """
    Modifica los datos de un producto seleccionado sin alterar su id.

    Parámetros:
    - producto (StringVar): nuevo nombre del producto
    - precio (DoubleVar): nuevo precio
    - stock (DoubleVar): nuevo stock
    - tree (ttk.Treeview): tabla de productos

    Retorna:
    - None
    """
    seleccionado = tree.focus()

    if not seleccionado:
        showwarning("Atención", "Seleccione un producto para modificar")
        return

    valores = tree.item(seleccionado, "values")
    producto_original = valores[1]

    modificar(
        producto_original,
        producto.get(),
        precio.get(),
        stock.get()
    )

    actualizar_treeview(tree)


def actualizar_treeview(mitreview, producto=None):
    """
    Actualiza el contenido del Treeview consultando la base de datos.

    Si se recibe un nombre de producto, realiza una búsqueda filtrada.
    Si no, muestra todos los registros.

    Parámetros:
    - mitreview (ttk.Treeview): tabla a actualizar
    - producto (str, opcional): texto de búsqueda

    Retorna:
    - None
    """
    mitreview.delete(*mitreview.get_children())

    resultado = buscador(producto)

    for fila in resultado:
        mitreview.insert("", "end", values=(fila[0], fila[1], fila[2], fila[3]))


def validar_precio(precio_texto):
    """
    Valida que el precio ingresado sea un número positivo utilizando
    una expresión regular.

    Parámetros:
    - precio_texto (str): valor del precio ingresado

    Retorna:
    - bool: True si el precio es válido, False en caso contrario
    """
    if not re.fullmatch(r"\d+(\.\d+)?", precio_texto):
        showerror("Error", "El precio debe ser un número válido")
        return False

    if float(precio_texto) <= 0:
        showerror("Error", "El precio debe ser mayor a 0")
        return False

    return True


# ######################################
# GUI
# ######################################
root = Tk()

root.title("Productos")


# Etiquetas
label_producto = Label(root, text="Producto:\n")
label_producto.grid(row=0, column=0, sticky="w")
label_precio = Label(root, text="Precio:\n")
label_precio.grid(row=1, column=0, sticky="w")
label_stock = Label(root, text="Stock:\n")
label_stock.grid(row=2, column=0, sticky="w")
label_buscador = Label(root, text="Buscador\n")
label_buscador.grid(row=0, column=6)
label_producto_buscado = Label(root, text="Producto:")
label_producto_buscado.grid(row=1, column=6)


# Variables
producto_nombre = StringVar()
precio_valor = DoubleVar()
stock_valor = DoubleVar()
buscador_nombre = StringVar()


# Entradas
entry_producto = Entry(root, textvariable=producto_nombre)
entry_producto.grid(row=0, column=1, sticky="nw")
entry_precio = Entry(root, textvariable=precio_valor)
entry_precio.grid(row=1, column=1, sticky="nw")
entry_stock = Entry(root, textvariable=stock_valor)
entry_stock.grid(row=2, column=1, sticky="nw")
entry_buscador = Entry(root, textvariable=buscador_nombre)
entry_buscador.grid(row=2, column=6, sticky="n")


# Tabla
tree = ttk.Treeview(root, columns=("col1", "col2", "col3", "col4"), show="headings")
tree.column("col1", width=80, anchor=W)
tree.column("col2", width=80, anchor=W)
tree.column("col3", width=100, anchor=W)
tree.column("col4", width=100, anchor=W)

tree.heading("col1", text="Id")
tree.heading("col2", text="Producto")
tree.heading("col3", text="Precio")
tree.heading("col4", text="Stock")

tree.grid(column=0, row=4, columnspan=5, sticky="nsew")


# Botones
boton_añadir = Button(root, text="Añadir", command=lambda: funcion_añadir(producto_nombre, precio_valor, stock_valor, tree))
boton_añadir.grid(row=2, column=4)
boton_buscar = Button(root, text="Buscar", command=lambda: actualizar_treeview(tree, buscador_nombre.get()))
boton_buscar.grid(row=0, column=7)
boton_modificar = Button(root, text="Modificar", command=lambda: funcion_modificar(producto_nombre, precio_valor, stock_valor, tree))
boton_modificar.grid(row=1, column=7)
boton_eliminar = Button(root, text="Eliminar", command=lambda: funcion_eliminar(tree))
boton_eliminar.grid(row=2, column=7)


root.mainloop()