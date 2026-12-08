# ---MAIN---
import f
datos = []
eleccion=0
while eleccion >6 or eleccion <=0:
    try:
        eleccion =int(input("Bienvenido al polideportivo El Romeral,elija una opcion (del 1 al 6)\
        \n 1: Insertar elemento \n 2: Buscar Elemento \n 3: Modificar Elemento\
        \n 4: Eliminar Elemento \n 5: Mostrar todos \n 6: Salir\
        \n Elige que operacion realizar:"))

    except ValueError:
        print("Error:No es un numero")
        eleccion = 0
    else:
        if eleccion > 6 or eleccion <= 0:
            print("Error: Debe escribir un numero del 1 al 6")
            eleccion = 0
        else:
            if (eleccion==1):
                f.insertarElemento(datos)
                eleccion=0
            elif (eleccion==2):
                f.buscarElemento(datos)
                eleccion=0
            elif (eleccion==3):
                f.modificarElemento(datos)
                eleccion=0
            elif (eleccion==4):
                f.eliminarElemento(datos)
                eleccion=0    
            elif (eleccion==5):
                f.mostrarElementos(datos)
                eleccion=0
            elif (eleccion==6):
                print("Nos vemos")

