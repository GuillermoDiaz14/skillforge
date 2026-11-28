from disp_entrada import DispositivoEntrada

class Teclado(DispositivoEntrada): #Heredamos la clase DispositivoEntrada
    id_teclado=0

    def __init__(self,marca,tipo_entrada):
        Teclado.id_teclado += 1
        self.id_teclado=Teclado.id_teclado
        super().__init__(marca,tipo_entrada) #Inicializamos        

    def __str__(self):
        return (f"Id teclado: {self.id_teclado},   Marca: {self.marca}, Tipo de entrada: {self.tipo_entrada}")

if __name__=="__main__":
    teclado1=Teclado("HP","USB")

    print(teclado1)