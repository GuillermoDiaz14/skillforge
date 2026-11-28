class Animal:
    def hacer_sonido(self):
        print("El animal hace un sonido.")

class Perro(Animal):
    def hacer_sonido(self):
        print("El perro ladra.")

class Gato(Animal):
    def hacer_sonido(self):
        print("El gato maúlla.")

#funcion polimorfica
def reproducir_sonido(animal): #de acuerdo al tipo de objeto que se le pase, se ejecutara el metodo hacer_sonido() correspondiente
        animal.hacer_sonido()

# Programa principal

# Crear instancias de las clases
mi_perro = Perro()
mi_gato = Gato()

# Llamar a la función con diferentes objetos
reproducir_sonido(mi_perro)  # Imprime "El perro ladra."
reproducir_sonido(mi_gato)  # Imprime "El gato maúlla."
