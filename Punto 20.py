# Realizar un algoritmo que registre los movimientos de un robot, los datos que se guardan son
# cantidad de pasos y dirección –suponga que el robot solo puede moverse en ocho direcciones:
# norte, sur, este, oeste, noreste, noroeste, sureste y suroeste–. Luego desarrolle otro algoritmo
# que genere la secuencia de movimientos necesarios para hacer volver al robot a su lugar de
# partida, retornando por el mismo camino que fue.

direccionesOpuestas = {
    "norte": "sur",
    "sur": "norte",
    "este": "oeste",
    "oeste": "este",
    "noreste": "suroeste",
    "noroeste": "sureste",
    "sureste": "noroeste",
    "suroeste": "noreste"
}

movimientos = []

def registrar_movimientos():
    print("Ingrese movimientos del robot (escriba 'fin' para terminar):")
    
    while True:
        mov = input("Movimiento: ").lower()
        
        if mov == "fin":
            break
        
        if mov in direccionesOpuestas:
            movimientos.append(mov)
        else:
            print("Movimiento inválido")

def volver_al_inicio():
    camino_vuelta = []
    
    while movimientos:
        ultimo = movimientos.pop()
        camino_vuelta.append(direccionesOpuestas[ultimo])
    
    return camino_vuelta

registrar_movimientos()

print("Camino de regreso:")
camino = volver_al_inicio()

for paso in camino:
    print(paso)