# funcionn para crear una lista que almacena estudiantes
def crear_lista_estudiantes(numeroEstudiantes):
    estiadiantes=[]
    for _ in range(numeroEstudiantes):
        estuadiante={}
        estuadiante["id"]=input("id: ")
        estuadiante["nombre"]=input("nombre completo: ")
        estuadiante["documento"]=input("cual es su documento: ")
        estuadiante["semestre"]=input("semestre cursado: ")
        estiadiantes.append(estuadiante)
    return estiadiantes

#las funciones se prueban invocando la funcion (llamarlas)
resultado=crear_lista_estudiantes(3)
print(resultado)
