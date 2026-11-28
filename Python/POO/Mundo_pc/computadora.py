from monitor import Monitor
from teclado import Teclado
from raton import Raton


class Computadora :
    id_computadora = 0

    def __init__(self, nombre,monitor,teclado,raton):
        Computadora.id_computadora+=1
        self.id_computadora=Computadora.id_computadora
        self.monitor=monitor
        self.teclado=teclado
        self.raton=raton
        self.nombre=nombre 

    def __str__(self):
        return f"Id computadora: {self.id_computadora}, Nombre: {self.nombre},  Monitor: {self.monitor},  Teclado: {self.teclado}, Raton: {self.raton}"

if __name__=="__main__":
    nombre_pc="Desktop  1"
    monitor1=Monitor("Samsung","HDMI","24 pulgadas")
    teclado1=Teclado("Mx keys","USB")
    raton1=Raton("Logi","USB")
    
    compu1=Computadora(nombre_pc,monitor1,teclado1,raton1)
    print(compu1)