import tkinter as tk
from tkinter import messagebox

#def abrir():


#crear ventana
ventana = tk.Tk()
ventana.title("Gestor Inteligente de Clientes 'GIC'")
ventana.config(width= 1000, hegith=1000)

#Crear un usuario .LABEL
label_crear_nombre = tk.Label(text="Ingrese un nombre de usuario")
label_crear_nombre.place(x=50, y=40)

#Crear un usuario .INPUT USUARIO
entrada_crear_nombre = tk.Entry()
entrada_crear_nombre.place(x=50, y=70)


#Editar un usuario .LABEL
label_editar_nombre = tk.Label(text="Ingrese el nombre de usuario que desea EDITAR ")
label_editar_nombre.place(x=50, y=100)

#Editar un usuario .INPUT USUARIO
entrada_editar_nombre = tk.Entry()
entrada_editar_nombre.place(x=50, y=130)


#Eliminar un usuario .LABEL
label_eliminar_nombre = tk.Label(text="Ingrese el nombre de usuario que desea ELIMINAR ")
label_eliminar_nombre.place(x=50, y=100)

#Eliminar un usuario .INPUT USUARIO
entrada_eliminar_nombre = tk.Entry()
entrada_eliminar_nombre.place(x=50, y=190)


#cierre mainloop
ventana.mainloop()

