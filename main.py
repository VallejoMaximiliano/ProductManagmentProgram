# ######################################
# Importaciones
# ######################################
from tkinter import Label, Entry, Tk, StringVar, DoubleVar, W, E, Button
from tkinter.messagebox import *
from tkinter import ttk
from database import *


def funcion_añadir(producto, precio, stock, tree): 
    retorno = alta(producto.get(), precio.get(), stock.get(), tree)
    print(retorno)
    actualizar_treeview(tree)
    producto.set("---")

def actualizar_treeview(mitreview):
    records = mitreview.get_children()
    for element in records:
        mitreview.delete(element)

    datos=buscador()

    resultado = datos.fetchall()
    for fila in resultado:
        print(fila)
        mitreview.insert("", 0, text=fila[0], values=(fila[1], fila[2], fila[3]))

# ######################################
# GUI
# ######################################
root = Tk()

root.title("Productos")


producto = Label(root, text="Producto:\n")
producto.grid(row=0, column=0, sticky="w")

precio = Label(root, text="Precio:\n")
precio.grid(row=1, column=0, sticky="w")

stock = Label(root, text="Stock:\n")
stock.grid(row=2, column=0, sticky="w")

buscador = Label(root, text="Buscador\n")
buscador.grid(row=0, column=6)

producto_buscado = Label(root, text="Producto:")
producto_buscado.grid(row=1, column=6)

#--> Variables para tomar los datos
producto_nombre, precio_valor, stock_valor, buscador_nombre = StringVar(), DoubleVar(), DoubleVar(), StringVar()

entry_producto = Entry(root, textvariable = producto_nombre)
entry_producto.grid(row=0, column=1, sticky="nw")

entry_precio = Entry(root, textvariable = precio_valor)
entry_precio.grid(row=1, column=1, sticky="nw")

entry_stock = Entry(root, textvariable = stock_valor)
entry_stock.grid(row=2, column=1, sticky="nw")

entry_buscador = Entry(root, textvariable = buscador_nombre)
entry_buscador.grid(row=2, column=6, sticky="n")


tree = ttk.Treeview( root, columns=("col1", "col2", "col3", "col4"), show="headings")

tree.column("col1", width=80, anchor=W)
tree.column("col2", width=80, anchor=W)
tree.column("col3", width=100, anchor=W)
tree.column("col4", width=100, anchor=W)

tree.heading("col1", text="Id")
tree.heading("col2", text="Producto")
tree.heading("col3", text="Precio")
tree.heading("col4", text="Stock")

tree.grid(column=0, row=4, columnspan=5, sticky="nsew")


def funcion():
    print("Hola")


boton_añadir = Button(root, text="Añadir", command=lambda:funcion_añadir(producto_nombre, precio_valor, stock_valor, tree))
boton_añadir.grid(row=2, column=4)

boton_buscar = Button(root, text="Buscar", command=funcion)
boton_buscar.grid(row=0, column=7)

boton_modificar = Button(root, text="Modificar", command=funcion)
boton_modificar.grid(row=1, column=7)

boton_eliminar = Button(root, text="Eliminar", command=funcion)
boton_eliminar.grid(row=2, column=7)


root.mainloop()