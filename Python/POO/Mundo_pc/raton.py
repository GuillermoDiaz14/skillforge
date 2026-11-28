from disp_entrada import DispositivoEntrada

class Raton(DispositivoEntrada):
    id_raton=0

    def __init__(self,marca,tipo_entrada):
        Raton.id_raton+=1
        self.id_raton=Raton.id_raton
        super().__init__(marca,tipo_entrada) #Inicializamos

    def __str__(self):
        return (f"Id raton: {self.id_raton},   Marca: {self.marca}, Tipo de entrada: {self.tipo_entrada}")


if __name__=="__main__":
    raton1=Raton("HP","USB")
    print(raton1)