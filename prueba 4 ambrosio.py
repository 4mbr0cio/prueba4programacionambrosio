
#validacion
def validar_pelicula(pelicula):
    return pelicula.strip() != ""

def validar_duracion(duracion):
    return duracion.isdigit() and int(duracion) > 0

def validar_calificacion(calificacion):
    try:
        valor = float(calificacion)
        return 0 <= valor <= 10
    except ValueError:
        return False

def validar_disponible(disponible):
    try:
        return disponible.lower() in ["si", "no"]
    except AttributeError:
        return False
    
#MENU 

def mostrar_menu():
    print("1.-Agregar pelicula:")
    print("2.-Buscar pelicula:")
    print("3.-Eliminar pelicula:")
    print("4.-Actualizar disponibilidad:")
    print("5.-Mostrar peliculas")
    print("6.-Salir:")

def leer_opcion():
    while True:
        try:
            opcion = int(input("ingrese opcion (1-6): "))
            if 1 <= opcion <= 6:
                return opcion
            else:
                print("opcion invalida, intente denuevo.")
        except ValueError:
            print("opcion invalida, debe ingresar un numero valido entre 1 y 6")


#funciones de menu:

def agregar_pelicula(lista):
    titulo = input("Ingrese el nombre de la pelicula: ")
    if not validar_pelicula(titulo):
        print("Error: el nombre de la pelicula no puede estar vacio.")
        return

    duracion = input("ingrese la duracion de la pelicula (en minutos): ")
    if not validar_duracion(duracion):
        print("Error: la duracion debe ser un numero positivo.")
        return

    calificacion = input("ingrese la calificacion de la pelicula (0.0-10.0): ")
    if not validar_calificacion(calificacion):
        print("Error: la calificacion debe ser un numero entre 0.0 y 10.0")
        return

    

    pelicula = {
        "titulo": titulo,
        "duracion": int(duracion),
        "calificacion": float(calificacion),
        "disponibilidad": False
    }
    lista.append(pelicula)
    print("pelicula agregada correctamente.")


def buscar_pelicula(peliculas, titulo):
    for i in range(len(peliculas)):
        if peliculas[i]["titulo"]== titulo:
            return i
    return -1
    
            

def eliminar_pelicula(peliculas):
    titulo = input("Ingrese el nombre de la pelicula a eliminar: ")
    posicion = buscar_pelicula(peliculas, titulo)
    if posicion == -1:
        print("la pelicula no se encuentra registrada.")
    else:
        peliculas.pop(posicion)
        print("pelicula eliminada correctamente.")


def actualizar_disponibilidad(peliculas):
    for pelicula in peliculas:
        if pelicula["calificacion"] >= 7.0:
            pelicula["disponible"] = True
        else:
            pelicula["disponible"]= False


def mostrar_peliculas(peliculas):
    if len(peliculas) == 0:
        print("no hay peliculas registradas.")
        return
    for pelicula in peliculas:
        disponible = "disponible" if pelicula["disponibilidad"] else "no disponible"
        print(f"Titulo: {pelicula['titulo']}, Duracion: {pelicula['duracion']} min, Calificacion: {pelicula['calificacion']}, Disponible: {disponible}")

#programa principal

peliculas =[]

while True:
    mostrar_menu()
    opcion = leer_opcion()

    if opcion == 1:
        agregar_pelicula(peliculas)

    elif opcion == 2:
        titulo = input("ingrese nombre de la pelicula a buscar: ")

        posicion = buscar_pelicula(peliculas, titulo)

        if posicion != -1:
            print("\n pelicula encontrada")
            print("posicion:", posicion)
            print(peliculas[posicion])
        else:
            print("la pelicula no existe. ")
        

    elif opcion == 3:
        eliminar_pelicula(peliculas)

    elif opcion == 4:
        actualizar_disponibilidad(peliculas)
        print("peliculas actualizadas correctamente")

    elif opcion == 5:
        mostrar_peliculas(peliculas)
    
    elif opcion == 6:
        print("¡gracias por usar el sistema, vuelva pronto!")
        break











    

