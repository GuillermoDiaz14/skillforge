class Persona:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad
    
    #sobreescritura del metodo __str__      
    def __str__(self):
        return f"Persona(nombre={self.nombre}, edad={self.edad},Direccion de memoria={super.__str__(self)})"   
    #usamos super().__str__(self) para llamar al metodo __str__ de la clase padre (object) y obtener la direccion de memoria del objeto. 
    #Esto nos permite incluir la direccion de memoria en la representacion en cadena del objeto Persona.

#programa principal
persona1 = Persona("Juan", 30)
print(persona1)  # Imprime: Persona(nombre=Juan, edad=30,Direccion de memoria=<__main__.Persona object at 0x...>)
