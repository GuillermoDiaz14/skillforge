class Biblioteca:
    def __init__(self, nombre):
        self._nombre = nombre
        self._libros = []

    print("Sistema de Biblioteca")
      
    def agregar_libro(self, libro):
        self._libros.append(libro)
    
    def mostrar_libros_por_genero(self, genero):
        print(f"Libros de género {genero} en la biblioteca {self._nombre}:")
        for libro in self._libros:
            if libro.genero.lower() == genero.lower():
                print(f"- {libro.titulo} por {libro.autor}")

    def mostrar_libros_por_autor(self, autor):
        print(f"Libros de autor {autor} en la biblioteca {self._nombre}:")
        for libro in self._libros:
            if libro.autor.lower() == autor.lower():
                print(f"- {libro.titulo} ({libro.genero})")

    def mostrar_todos_los_libros(self):
        print(f"Todos los libros en la biblioteca {self._nombre}:")
        for libro in self._libros:
            print(f"- {libro.titulo} por {libro.autor} ({libro.genero})")

    def buscar_libro_por_titulo(self, titulo):
        for libro in self._libros:
            if libro.titulo.lower() == titulo.lower():
                return libro
        return None

    #getters de la clase biblioteca
    @property
    def nombre(self):
        return self._nombre
    @property
    def libros(self):
        return self._libros