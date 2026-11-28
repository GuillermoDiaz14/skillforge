class Orden:
    id_orden=0

    def __init__(self,computadora):
        Orden.id_orden+=1
        self.computadoras=computadora
        
    def __str__(self):
        lista_computadoras=""
        for computadora in self.computadoras:
            lista_computadoras+='\n'+computadora.__str__()
        return f"Id Orden: {self.id_orden}, Computadoras: {lista_computadoras}"

    def agregar_orden(self,computadora):
        self.computadora.append(computadora)

