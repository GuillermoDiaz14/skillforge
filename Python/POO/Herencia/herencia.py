class Animal:
    def comer(self):
        print("El animal está comiendo.")

    def dormir(self):
        print("El animal está durmiendo.")

class Perro(Animal):
    def ladrar(self):
        print("El perro está ladrando.")

#sobreescritura del metodo dormir
    def dormir(self):
        print("El perro está durmiendo en su cama.")

#programa principal
mi_perro = Perro()
mi_perro.comer()  # Heredado de la clase Animal
mi_perro.dormir()  # Sobreescrito en la clase Perro
mi_perro.ladrar()  # Método específico de la clase Perro    
 