def validar_nombre(nombre):
    if nombre.strip() != " ":
     return True
    return False
    
def validar_edad(edad):
    try:
        edad = int(edad)
        if edad >= 0:
            return True
    except:
        return False

def validar_nota(nota):
    try:
        nota = float(nota)
        if nota >= 1.0 or nota <= 7.0:
            return True
    except:
        return False
    

def agregar_estudiante(lista):
    print("Agregar estudiante")
    nombre = input("Ingrese nombre: ")
    edad = int(input("Ingrese su edad: "))
    nota = float(input("Ingrese nota: "))

    nombre_valido = validar_nombre
    edad_valida = validar_edad
    nota_valida = validar_nota

    if nombre_valido and edad_valida and nota_valida:
        estudiante = {
        "nombre": nombre,
        "edad": edad,
        "nota": nota,
        "aprobado": False
        }

        lista.append(nombre)
        print("Estudiante agregado correctamente")
    else:
        print("Error. Datos inválidos")
        

        
def buscar_estudiante(lista, nombre_buscado):
    for i in range(len[lista]):
        if lista [i]["nombre"] == nombre_buscado:
            return i
    return -1


def eliminar_estudiante(lista):
    nombre = input("Ingrese nombre de estudiante a eliminar: ")
    posicion = buscar_estudiante(lista, nombre)

    if posicion != -1:
        lista.pop(posicion)
        print("Estudiante eliminado correctamente")
    else:
        print("El estudiante", nombre, "no se encuentra registrado.")

def actualizar_estados(lista):
    for nota in lista:
    
        if nota["nombre"] >= 1.0 or nota["nombre"] <= 7.0:
            nota ["APROBADO"] == True
        else:
            nota ["REPROBADO"] == False
        

def mostrar_estudiante(lista):
    actualizar_estados(lista)

    if len(lista) == 0:
        print("No existen estudiantes registrados")
        return

    for nombre in lista:
        print("Nombre:",nombre ["nombre"])
        print("Edad:", nombre ["edad"])
        print("Nota:", nombre["nota"])
        if nombre["disponible"]:
              print("Estado: APROBADO")
        else:
              print("Estado: REPROBADO")


def mostrar_menu():

    print("====MENÚ PRINCIPAL====")
    print("1. Agregar estudiante")
    print("2. Buscar estudiante")
    print("3. Eliminar estudiante")
    print("4. Actualizar estados")
    print("5. Mostrar estudiantes")
    print("6. Salir")
    print("======================")


def leer_opcion():
    try:
        opcion = input("Seleccione una opción (1/6)")
        return opcion
    except:
        return -1


def main():
    nombre = []
    while True:
        mostrar_menu()
        opcion = leer_opcion()
        if opcion == 1:
            agregar_estudiante(nombre)
        elif opcion == 2:
            nombre = input("Ingrese su nombre: ")
            posicion = buscar_estudiante(nombre)
            if posicion != -1:
                print(nombre[posicion])
            else:
                print("Estudiante no encontrado.")
        elif opcion == 3:
            eliminar_estudiante(nombre)
        elif opcion == 4:
            actualizar_estados(nombre)
        elif opcion == 5:
            mostrar_estudiante(nombre)
        elif opcion == 6:
            print("Gracias por usar el sistema. Vuelva Pronto.")
            break
        else:
            print("Error. Debe ingresar una opción válida.")
main()
