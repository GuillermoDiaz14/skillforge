from disp_entrada import DispositivoEntrada

class Monitor(DispositivoEntrada):
    id_monitor=0

    def __init__(self,marca, tipo_entrada, tamanio):
        Monitor.id_monitor+=1
        self.id_monitor=Monitor.id_monitor
        self.tamanio=tamanio
        super().__init__(marca,tipo_entrada)

    def __str__(self):
        return (f"Id Monitor: {self.id_monitor}, Tamaño: {self.tamanio}   Marca: {self.marca}, Tipo de entrada: {self.tipo_entrada}")
        
if __name__=="__main__":
    monitor1=Monitor("Samsung","HDMI","24 pulgadas")
    print(monitor1)
