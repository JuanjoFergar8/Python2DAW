# ---FUNCIONES---
def insertarElemento(datos):
    """Pide los datos de un cliente, valida y lo añade a la lista."""
    # Validamos que el ID sea un número
    try:
        id_cliente = int(input("ID del cliente: "))
        idvalida = True

        # Comprobamos que el ID no esté repetido
        for c in datos:
            if c["id"] == id_cliente:
                print("Error: ya existe un cliente con ese ID.")
                idvalida = False

            #Insertamos el cliente
        if idvalida:
            nombre = input("Nombre del cliente: ")
            actividad = input("Actividad: ")
            datos.append({"id": id_cliente, "nombre": nombre, "actividad": actividad})
            print("Cliente añadido.")
        
    except ValueError:
        print("Error: el ID debe ser un número.")



def buscarElemento(datos):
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



def modificarElemento(datos):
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



def eliminarElemento(datos):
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



def mostrarElementos(datos):
    """Imprime todos los clientes de la lista."""
    
    if len(datos) == 0:
        print("No hay clientes.")

    # Si hay clientes, los imprimimos con formato
    else:
        for c in datos:
            print("ID: " + str(c['id']) + " - Nombre: " + c['nombre'] + " - Actividad: " + c['actividad'])



