import tkinter as tk 
from tkinter import messagebox
from funciones_log import *

#from clases_clientes import *
#Se le da el alias tk. 

class Cliente:
    def __init__(self, rut, nombre, correo, telefono, direccion):
        self.rut = rut
        self.nombre = nombre
        self.correo = correo
        self.telefono = telefono
        self.direccion = direccion

#Sub clase Cliente Regular
class ClienteRegular(Cliente):
    def __init__(self,nombre,rut,email,telefono,direccion,regular):
        super().__init__(nombre,rut,email,telefono,direccion)
        self.regular = regular

#Sub clase Cliente Premium
class ClientePremium(Cliente):
    def __init__(self,nombre,rut,email,telefono,direccion,premium):
        super().__init__(nombre,rut,email,telefono,direccion)
        self.premium = premium 

#Sub clase Cliente Corporativo
class ClienteCorporativo(Cliente):
    def __init__(self,nombre,rut,email,telefono,direccion,corporativo):
        super().__init__(nombre,rut,email,telefono,direccion)
        self.corporativo = corporativo


class RegistroClientes:
    def __init__(self):
        self.cliente = []


        



registro = RegistroClientes() 

def agregar_clientes(self, cliente):
    self.cliente.append(cliente)

    try:
        rut = int(entrada_rut.get())
        nombre = entrada_nombre.get()
        correo = entrada_correo.get()
        telefono = int(entrada_telefono.get())
        direccion = entrada_direccion.get()

        cliente = Cliente(rut, nombre, correo, telefono, direccion)

        registro.agregar_cliente(cliente)

        messagebox.showinfo("Correcto", "Automovil agregado")

        log_cliente_creado()

        limpiar()

    except ValueError as error:
        messagebox.showerror("Error", str(error))

def mostrar_clientes(self):
    datos = []
    for cliente in self.cliente:
        datos.append(cliente.nombre)
    return datos 


def modificar_cliente(self, cliente):
    log_cliente_modificado()
    pass 


def eliminar_cliente(self):
    log_cliente_eliminado()
    pass




def limpiar():
    entrada_rut.delete(0, tk.END)
    entrada_nombre.delete(0, tk.END)
    entrada_correo.delete(0, tk.END)
    entrada_telefono.delete(0, tk.END)
    entrada_direccion.delete(0, tk.END)


#TKINTER
#Crear ventana
ventana = tk.Tk() #alias tk con clase Tk, y la esta guardando en ventana.

#Seteo ventana
ventana.config(width=700,height=650) 
ventana.title("Gestor Inteligente de Clientes 'GIC'") 

#LABEL TITULO 1
etiqueta = tk.Label(text="Ingrese los datos del cliente")
etiqueta.place(x=50, y=20)


#seteo de texto RUT
label_rut = tk.Label(text="Rut")
label_rut.place(x=50, y=40)
#INPUT RUT
entrada_rut =tk.Entry()
entrada_rut.place(x=180, y=40)

#seteo de texto NOMBRE
label_nombre = tk.Label(text="Nombre")
label_nombre.place(x=50, y=70)
#INPUT NOMBRE
entrada_nombre = tk.Entry() #Va vacio porque es una entrada de texto
entrada_nombre.place(x=180, y=70)


#seteo de texto CORREO
label_correo = tk.Label(text="Correo electronico")
label_correo.place(x=50, y=100)
#INPUT CORREO   
entrada_correo = tk.Entry() #Va vacio porque es una entrada de texto
entrada_correo.place(x=180, y=100)

#seteo de texto TELEFONO
label_telefono = tk.Label(text="Telefono")
label_telefono.place(x=50, y=130)
#INPUT TELEFONO  
entrada_telefono = tk.Entry() #Va vacio porque es una entrada de texto
entrada_telefono.place(x=180, y=130)

#seteo de texto DIRECCION
label_direccion = tk.Label(text="Dirección")
label_direccion.place(x=50, y=160)
#INPUT DIRECCION 
entrada_direccion = tk.Entry() #Va vacio porque es una entrada de texto
entrada_direccion.place(x=180, y=160)


#BOTONES
#Boton Agregar Clientes
boton_agregar_clientes = tk.Button(text="Agregar Cliente",command=agregar_clientes) #Botoncito, necesita coordenadas para ubicarse en el espacio. Lleva tambien la funcion saludar definida más arriba, que aparecerá en la terminal.
boton_agregar_clientes.place(x=50, y=200)


#Boton mostrar Clientes. 
boton_mostrar_clientes = tk.Button(text="Mostrar clientes",command=mostrar_clientes) #Botoncito, necesita coordenadas para ubicarse en el espacio. Lleva tambien la funcion saludar definida más arriba, que aparecerá en la terminal.
boton_mostrar_clientes.place(x=150, y=200)


#Boton mostrar Clientes. 
boton_mostrar_clientes = tk.Button(text="Eliminar Cliente",command=eliminar_cliente) #Botoncito, necesita coordenadas para ubicarse en el espacio. Lleva tambien la funcion saludar definida más arriba, que aparecerá en la terminal.
boton_mostrar_clientes.place(x=250, y=200)



#Cajita para mostrar los inputs ya agregados
lista = tk.Listbox(width=100, height=20)
lista.place(x=40,y=280)



#Cierre con mainloop
ventana.mainloop()#Para que la ventana se mantenga abierta:
