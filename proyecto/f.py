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

        #Recorre la lista y encuentra un cliente por id
        for c in datos:
            if c["id"] == idCliente:
                print("Encontrado: " + str(c['id']) + " - Nombre: " + c['nombre'] + " - Actividad: " + c['actividad'])
                encontrado = True

        if not encontrado:
            print("No se ha encontrado ningún cliente con ese ID.")

    except ValueError:
        print("Error: el ID debe ser un número.")
    preguntar(0, datos)



def modificarElemento(datos, preguntar):
    """Pregunta un ID y permite cambiar el nombre y la actividad del cliente."""
    encontrado = False
    try:
        idCliente = int(input("Dime el id del cliente a modificar: "))

        #Recorre la lista y encuentra un cliente por id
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
    """Pregunta un ID y borra el cliente de la lista si existe."""
    encontrado = False
    try:
        idCliente = int(input("Dime el id del cliente a eliminar: "))

        #recorre la lista y encuentra un cliente por id
        for c in datos:
            if c["id"] == idCliente:
                datos.remove(c)
                print("Cliente eliminado.")
                encontrado = True
                break

        if not encontrado:
            print("No se ha encontrado ningún cliente con ese ID.")
    except ValueError:
        print("Error: el ID debe ser un número.")
    preguntar(0, datos)



def mostrarElementos(datos, preguntar):
    """Imprime todos los clientes de la lista."""
    
    if len(datos) == 0:
        print("No hay clientes.")

    # Si hay clientes, los imprimimos con formato
    else:
        for c in datos:
            print("ID: " + str(c['id']) + " - Nombre: " + c['nombre'] + " - Actividad: " + c['actividad'])
    preguntar(0, datos)



def opciones(eleccion,datos,preguntar):
    """Llama a la función correspondiente a la opción elegida."""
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