# ---FUNCIONES---
def insertarElemento(datos, preguntar):
    """Pide los datos de un cliente, valida y lo añade a la lista."""
    # Validamos que el ID sea un número
    try:
        id_cliente = int(input("ID del cliente: "))

        # Comprobamos que el ID no esté repetido
        for c in datos:
            if c["id"] == id_cliente:
                print("Error: ya existe un cliente con ese ID.")
                preguntar(0, datos)
                return

        nombre = input("Nombre del cliente: ")
        actividad = input("Actividad: ")
        datos.append({"id": id_cliente, "nombre": nombre, "actividad": actividad})
        print("Cliente añadido.")
        
    except ValueError:
        print("Error: el ID debe ser un número.")
    preguntar(0, datos)


    
def buscarElemento(datos, preguntar):
    """Pregunta un ID y muestra el cliente si existe."""
    encontrado = False
    try:
        idCliente = int(input("Dime el id del cliente a buscar: "))
    
        for c in datos:
            if c["id"] == idCliente:
                print("Encontrado: "+ str(c['id'])+ " - Nombre: " + c['nombre']+ " - Actividad: " + c['actividad'])
                encontrado = True

        if not encontrado:
            print("No se ha encontrado ningún cliente con ese ID.")
    except ValueError:
            print("Error: el ID debe ser un número.")
    preguntar(0, datos)



def modificarElemento(datos, preguntar):
    """Pregunta un ID y permite cambiar la actividad del cliente."""
    encontrado = False
    try:
        idCliente = int(input("Dime el id del cliente a modificar: "))

        for c in datos:
            if c["id"] == idCliente:
                encontrado = True
                nuevoNombre = input("Nuevo nombre: ")
                c["nombre"] = nuevoNombre
                nuevaActividad = input("Nueva actividad: ")
                c["actividad"] = nuevaActividad

        if not encontrado:
            print("No se ha encontrado ningún cliente con ese ID.")
    except ValueError:
        print("Error: el ID debe ser un número.")
    preguntar(0, datos)

def eliminarElemento(datos, preguntar):  
    eliminar= input("Indica qué ")
    preguntar(0, datos)
def mostrarElementos(datos, preguntar):
    mostrar= input("Indica qué ")
    preguntar(0, datos)
    
def opciones(eleccion,datos,preguntar):
    if (eleccion==1):
        return insertarElemento(datos,preguntar)
    elif (eleccion==2):
        return buscarElemento(datos,preguntar)    
    elif (eleccion==3):
        return modificarElemento(datos,preguntar)      
    elif (eleccion==4):
        return eliminarElemento(datos,preguntar)      
    elif (eleccion==5):
        return mostrarElementos(datos,preguntar)
    elif (eleccion==6):
        print("Nos vemos")

