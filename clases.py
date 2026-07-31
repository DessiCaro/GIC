
#Super clase Cliente
class Cliente:
    def __init__(self,nombre,rut,email,telefono,direccion):
        self.nombre = nombre
        self.rut = rut 
        self.email = email
        self.telefono = telefono
        self.direccion = direccion

#Sub clase Cliente Regular
class ClienteRegular:
    def __init__(self,nombre,rut,email,telefono,direccion,regular):
        super().__init__(nombre,rut,email,telefono,direccion)
        self.regular = regular

#Sub clase Cliente Premium
class ClientePremium:
    def __init__(self,nombre,rut,email,telefono,direccion,premium):
        super().__init__(nombre,rut,email,telefono,direccion)
        self.premium = premium 

#Sub clase Cliente Corporativo
class ClienteCorporativo:
    def __init__(self,nombre,rut,email,telefono,direccion,corporativo):
        super().__init__(nombre,rut,email,telefono,direccion)
        self.corporativo = corporativo

saas




