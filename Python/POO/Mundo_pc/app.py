from orden import Orden
from computadora import Computadora
from monitor import Monitor
from teclado import Teclado
from raton import Raton

class App:
    print("+++++Mundo PC+++++")

    nombre_pc1="Desktop  1"
    monitor1=Monitor("Samsung","HDMI","24 pulgadas")
    teclado1=Teclado("Mx keys","USB")
    raton1=Raton("Logi","USB")

    nombre_pc2="Desktop  2"
    monitor2=Monitor("Samsung","HDMI","24 pulgadas")
    teclado2=Teclado("Mx keys","USB")
    raton2=Raton("Logi","USB")

    nombre_pc3="Desktop  3"
    monitor3=Monitor("Samsung","HDMI","24 pulgadas")
    teclado3=Teclado("Mx keys","USB")
    raton3=Raton("Logi","USB")

    compu1=Computadora(nombre_pc1,monitor1,teclado1,raton1)
    compu2=Computadora(nombre_pc2,monitor2,teclado2,raton2)
    compu3=Computadora(nombre_pc3,monitor3,teclado3,raton3)

    # Creamos la primera orden
    primera_orden=[compu1,compu2,compu3]

    orden1=Orden(primera_orden)
    print(orden1)