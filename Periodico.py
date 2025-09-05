from Material_base import Materiales

class Periodico(Materiales):
    #Clase constructora de periódicos
    
    def __init__(self, titulo, autor, precio, fecha_publicacion):
        super().__init__(titulo, autor, precio)
        self.fecha_publicacion = fecha_publicacion
    
    def descripcion(self):
        #Sobrescribe el método descripcion para incluir fecha de publicación
        return f"Periódico: {self.titulo}, Autor: {self.autor}, Fecha: {self.fecha_publicacion}"