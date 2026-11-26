class Empleado:
    contador_empleado=0

    def __init__(self, nombre, departamento):
        self.nombre = nombre
        self.departamento = departamento
        Empleado.contador_empleado += 1

    @classmethod
    def obtener_contador_empleado(cls):
        return cls.contador_empleado