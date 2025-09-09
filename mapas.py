import os

from panelControl import cargarPanel
from modulos.menu import cargar_menu

#Variables que determinan cuanto se imprimira de espacio vacio y espacio lleno para crear el mapa
WIDTH_MAPA = 25
HEIHT_MAPA= 20

espacio_vacio = "   "
espacio_lleno= "[ ]"

#por cada cosa en la fila crea un rango de ancho
    #por cada cosa en la fila crea un rango de largo

coordenada_personaje = [5,15]
personaje = "🡱"

movimientos = 0


#objetos 
lista_objetos = [[15,10],[10,7],[8,15],[9,4]]


ico_objeto = "☀︎"
def cargar_mapa1(movimiento_personaje):
    global movimientos, personaje, coordenada_personaje

 

    # Menu
    cargar_menu()

    os.system("cls")
    if movimiento_personaje == "w":
        personaje = "🡱"
        coordenada_personaje[0] -= 1
        movimientos += 1
    elif movimiento_personaje == "s":
        personaje = "🡳"
        coordenada_personaje[0] += 1
        movimientos += 1
    elif movimiento_personaje == "a":
        personaje = "🡸"
        coordenada_personaje[1] -= 1
        movimientos += 1
    elif movimiento_personaje == "d":
        personaje = "🡺"
        coordenada_personaje[1] += 1
    


    movimientos += 1

    if movimientos >=55:
         print("Haz finalizado el juego")
         return False
    
        
    cargarPanel(coordenada_personaje, personaje, movimientos, len(lista_objetos))
 
    
 

    print("+"  + "-"* (WIDTH_MAPA * 3 - 1 ) + "+")
    for fila in range(HEIHT_MAPA):
        print("|", end="")
        for casilla in range(WIDTH_MAPA):

                estado = 0

                if(coordenada_personaje[0] == fila and coordenada_personaje[1]== casilla):
                    print(f" {personaje} " ,end= "")
                    #eliminar personaje del objeto 
                    for cada_objeto in lista_objetos:
                        if (cada_objeto [0] == fila and cada_objeto [1] == casilla ):
                              lista_objetos.remove  ([cada_objeto[0],cada_objeto[1]])




                else:
                    for cada_objeto in lista_objetos:
                        if (cada_objeto [0] == fila and cada_objeto [1] == casilla ):
                            

                         
                
                            print(f" {ico_objeto} ", end="")
                            estado = 1
                    if (estado == 0):
                            print(espacio_vacio, end="")


        print("|") 
    print("+"  + "-"* (WIDTH_MAPA * 3 - 1 )  + "+")