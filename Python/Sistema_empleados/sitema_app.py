print("Sistema de Empleados")
from empresa import Empresa
from empleado import Empleado

empresa1=Empresa("Nike")  

empresa1.agregar_empleado("Juan", "Ventas")
empresa1.agregar_empleado("Juan", "Ventas")
empresa1.agregar_empleado("Juan", "Ventas")
empresa1.agregar_empleado("Juan", "Ventas")
empresa1.agregar_empleado("Maria", "Marketing")
empresa1.agregar_empleado("Maria", "Marketing")
empresa1.agregar_empleado("Maria", "Marketing")

empresa1.mostrar_empleados_por_departamento("Ventas")
empresa1.mostrar_empleados_por_departamento("Marketing")

print(f"Total de empleados en la empresa {empresa1.nombre}: {Empleado.obtener_contador_empleado()}")