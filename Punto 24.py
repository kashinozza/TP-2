# Dada una pila de personajes de Marvel Cinematic Universe (MCU), de los cuales se dispone de
# su nombre y la cantidad de películas de la saga en la que participó, implementar las funciones
# necesarias para resolver las siguientes actividades:

class NodoPila:
    def __init__(self, info):
        self.info = info
        self.sig = None


class Pila:
    def __init__(self):
        self.cima = None

    def apilar(self, dato):
        nodo = NodoPila(dato)
        nodo.sig = self.cima
        self.cima = nodo

    def desapilar(self):
        if self.cima is not None:
            dato = self.cima.info
            self.cima = self.cima.sig
            return dato
        return None

    def pila_vacia(self):
        return self.cima is None
    
pila = Pila()

pila.apilar(("Groot", 6))
pila.apilar(("Iron Man", 10))
pila.apilar(("Black Widow", 9))
pila.apilar(("Captain America", 11))
pila.apilar(("Doctor Strange", 6))
pila.apilar(("Deadpool", 3))
pila.apilar(("Gamora", 5))
pila.apilar(("Drax", 6))
pila.apilar(("Rocket Raccoon", 6))
pila.apilar(("Captain Marvel", 4))
pila.apilar(("Ant-Man", 3))

# a. determinar en qué posición se encuentran Rocket Raccoon y Groot, tomando como posición uno la cima de la pila;

def buscar(pila, heroe):
    aux = Pila()
    posicion = 1
    encontrado = False

    while not pila.pila_vacia():
        personaje = pila.desapilar()

        nombre = personaje[0]
        peliculas = personaje[1]

        if nombre == heroe:
            print(nombre, "está en la posición:", posicion)
            encontrado = True
# c. determinar en cuantas películas participo la Viuda Negra (Black Widow);
            if nombre == "Black Widow":
                print("Black Widow participó en", peliculas, "películas.")

        aux.apilar(personaje)
        posicion += 1

    while not aux.pila_vacia():
        pila.apilar(aux.desapilar())

    if not encontrado:
        print("El héroe no está en la lista")

while True:
    heroe = input("Ingrese el nombre del héroe (o 'fin' para terminar): ")

    if heroe.lower() == "fin":
        break

    buscar(pila, heroe)

# b. determinar los personajes que participaron en más de 5 películas de la saga, además indicar la cantidad de películas en la que aparece

def mas_de_5(pila):
        aux = Pila()

        print("Personajes con más de 5 películas:")

        while not pila.pila_vacia():
            personaje = pila.desapilar()

            nombre = personaje[0]
            peliculas = personaje[1]

            if peliculas > 5:
                print(nombre, "participó en", peliculas, "películas.")

        aux.apilar(personaje)

        while not aux.pila_vacia():
            pila.apilar(aux.desapilar())

mas_de_5(pila)

# d. mostrar todos los personajes cuyos nombre empiezan con C, D y G.

def por_letra(pila):
    aux = Pila()

    print("Personajes que empiezan con C, D o G:")

    while not pila.pila_vacia():
        personaje = pila.desapilar()

        nombre = personaje[0]

        if nombre.startswith(("C", "D", "G")):
            print(nombre)

        aux.apilar(personaje)

por_letra(pila)