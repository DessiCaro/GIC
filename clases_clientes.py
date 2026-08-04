
#Super clase Cliente


class Cliente:
    def __init__(self, rut, nombre, correo, telefono, direccion):
        self.__rut = rut
        self.__nombre = nombre
        self.__correo = correo
        self.__telefono = telefono
        self.__direccion = direccion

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

    def agregar_cliente(self, cliente):
        try:
            rut = int(entrada_rut.get())
            nombre = entrada_nombre.get()
            correo = entrada_correo.get()
            telefono = int(entrada_telefono.get())
            direccion = entrada_direccion.get()

            if not isinstance(cliente, Cliente):
                messagebox.showinfo("Error", "Solo se aceptan objetos Cliente")
                raise TypeError("Solo se aceptan objetos Clientes")
                self.cliente.append(cliente)

        except ValueError as error:
            messagebox.showerror("Error", str(error))

    def mostrar_clientes(self):
        datos = []
        for cliente in self.cliente:
            datos.append(cliente.nombre)
        return datos 

registro = RegistroClientes() 



@property #GETTER RUT
def rut(self):
    return self.__rut

@rut.setter #SETTER RUT
def rut(self, valor):
    if len(valor) < 8:
        print("El rut debe tener al menos 8 caracteres")
    else:
        self.__rut = valor
    @property
    def nombre (self):
        return self.__nombre
    
    @nombre.setter
    def nombre(self,valor):
        if valor.strip() == "": #Este es "si es nombre vacio"
            print("El nombre no puede estar vaió")
        else: 
            self.__nombre = valor

    @property 
    def correo (self):
        return self.__correo
    
    @correo.setter
    def correo (self,valor):
        if "@" not in valor: #Si no hay un @ en el dato ingresado
            print("Correo electronico no válido")
        else:
            self.__correo = valor
    
    @property
    def telefono(self):
        return self.__telefono
    
    @telefono.setter
    def telefono(self,valor):
        if not valor.isdigit(): #si no son numeros.
            print("El telefono solo puede contener numeros")
        else:
            self.__telefono = valor

    @property
    def direccion (self):
        return self.__direccion
    
    @direccion.setter
    def direccion(self,valor):
        if valor.strip() == "":
            print("La dirección no puede estar vacia")
        else: 
            self.__direccion = valor


#Para actualizar correo
    def actualizar_correo(self,nuevo_correo):
        self.__correo = nuevo_correo
#Para actualizar telefono
    def actualizar_telefono(self,nuevo_telefono):
        self.__telefono = nuevo_telefono





def mostrar_clientes():
    @property 
    def correo (self):
        return self.__correo

#Agregar cliente Regular:
def agregar_ClienteRegular():
    try:
        rut = int(entrada_rut.get())
        nombre = entrada_nombre.get()
        correo = entrada_correo.get()
        telefono = int(entrada_telefono.get())
        direccion = entrada_direccion.get()


def agregar_rut():
    if not entrada_rut.isdigit():
        messagebox.showinfo("Ingrese un rut valido")
    else:
        self.__rut = entrada_rut.get()

    registro.agregar_cliente("Datos agregador correctamente")

    messagebox.showinfo("Éxito", "Cliente agregado correctamente")


def limpiar():
    entrada_rut.delete(0, tk.END)
    entrada_nombre.delete(0, tk.END)
    entrada_correo.delete(0, tk.END)
    entrada_telefono.delete(0, tk.END)
    entrada_direccion.delete(0, tk.END)


def mostrar_clientes():
    pass

def actualizar_cliente():
    pass

def eliminar_cliente():
    pass


