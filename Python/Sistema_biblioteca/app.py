
from biblioteca import Biblioteca
from libro import Libro


biblioteca1 = Biblioteca("Biblioteca Central")

print("Bienvenido al sistema de biblioteca")

libro1=Libro("Cien años de soledad", "Gabriel García Márquez", "Realismo mágico")
libro2=Libro("1984", "George Orwell", "Distopía")
libro3=Libro("El gran Gatsby", "F. Scott Fitzgerald", "Novela")

biblioteca1.agregar_libro(libro1)
biblioteca1.agregar_libro(libro2)
biblioteca1.agregar_libro(libro3)

#biblioteca1.mostrar_todos_los_libros()
#biblioteca1.mostrar_libros_por_genero("Distopía")
#biblioteca1.mostrar_libros_por_autor("Gabriel García Márquez")
buscar_libro = biblioteca1.buscar_libro_por_titulo("1984")
if buscar_libro:
    print(f"Libro encontrado: {buscar_libro.titulo} por {buscar_libro.autor} ({buscar_libro.genero})")
