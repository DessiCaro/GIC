
#Super clase Cliente
class Cliente:
    def __init__(self,nombre,rut,email,telefono,direccion,identificacion):
        self.__nombre = nombre
        self.__rut = rut 
        self.__email = email
        self.__telefono = telefono
        self.__direccion = direccion
        self.__identificacion = identificacion                

@property
def nombre(self):
    return self.__nombre




#Sub clase Cliente Regular
class ClienteRegular(Cliente):
    def __init__(self,nombre,rut,email,telefono,direccion,identificacion,regular):
        super().__init__(nombre,rut,email,telefono,direccion,identificacion)
        self.regular = regular

#Sub clase Cliente Premium
class ClientePremium(Cliente):
    def __init__(self,nombre,rut,email,telefono,direccion,identificacion,premium):
        super().__init__(nombre,rut,email,telefono,direccion,identificacion)
        self.premium = premium 

#Sub clase Cliente Corporativo
class ClienteCorporativo(Cliente):
    def __init__(self,nombre,rut,email,telefono,direccion,identificacion,corporativo):
        super().__init__(nombre,rut,email,telefono,direccion,identificacion)
        self.corporativo = corporativo




