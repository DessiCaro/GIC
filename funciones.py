#Funcion LOG - Cliente Creado
def log_cliente_creado():
    with open("log.txt", "a") as archivo:
        archivo.write("Cliente creado exitosamente\n")

#Funcion LOG - Cliente Modificado
def log_cliente_modificado():
    with open("log.txt", "a") as archivo:
        archivo.write("Cliente modificado exitosamente\n")

#Funcion LOG - Cliente Eliminado
def log_cliente_eliminado():
    with open("log.txt", "a") as archivo:
        archivo.write("Cliente eliminado exitosamente\n")
