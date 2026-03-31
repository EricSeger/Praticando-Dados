#Programa para limpeza espiritual do computador antes de começar os trabalhos
i = 0
contador = 0
rosario = 0
#declaração de lista com []
lista = []
while i < 49:
    #usar append para atribuir no fim da lista
    lista.append(input("Digite o código secreto: "))
    i+=1
    contador+=1
    if contador == 7:
        rosario+=1
        print(f"{rosario}.Amem")
        contador = 0


print(lista)