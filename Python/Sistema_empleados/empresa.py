from Sistema_empleados.empleado import Empleado

class Empresa:
    
    def __init__(self, nombre):
        self.nombre = nombre
        self.empleados = []

    def agregar_empleado(self,nombre, departamento):
        empleado = Empleado(nombre, departamento)
        self.empleados.append(empleado)
    
    def mostrar_empleados_por_departamento(self, departamento):
        contador = 0
        for empleado in self.empleados:
            if empleado.departamento == departamento:
                contador += 1
        return print(f"Total de empleados en el departamento {departamento}: {contador}")