from Material_base import Materiales

class Libro(Materiales):
    #Clase constructora de libros
    
    def __init__(self, titulo, autor, precio, paginas):
        super().__init__(titulo, autor, precio)
        self.paginas = paginas
    
    def descripcion(self):
        #Sobrescribe el método descripcion para incluir páginas
        return f"Libro: {self.titulo}, Autor: {self.autor}, Páginas: {self.paginas}"