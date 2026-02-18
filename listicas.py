#necesito registrar 200 notas de 1 a 5 y alamcenarlas en una variable 
import random 

notas=[]
for i in range(5):
    notaSimulada=random.randint(1,5)
    #llenando una lista en python 
    notas.append(notaSimulada)


#metodos utilies para trabajar con listas 
notas.insert(0,80)
#notas.remove(80)
#notas.pop(0)
notas.sort(reverse=True)
valor=notas.index(80)
notas.clear()
# elimina el dato que esta dentro del parentecis lo hace por valor notas.remove(80)
# elimina el dato por el indice y no por el valor notas.pop(0)
# los sort organizan los numeros de menor a mayor
# cuando el sort se necesita invertir se utiliza reverse=true
# cuando necesito obtener el indice de un valor predeterminado de una lista valor=notas.index(80)
# limpia la lista y ahorramos una variable notas.clear()

print(notas)
print(valor)