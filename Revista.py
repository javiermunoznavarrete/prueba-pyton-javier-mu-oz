from Material_base import Materiales

class Revista(Materiales):
    #Clase cosntructora de revistas
    
    def __init__(self, titulo, autor, precio, edicion):
        super().__init__(titulo, autor, precio)
        self.edicion = edicion
    
    def descripcion(self):
        """Sobrescribe el método descripcion para incluir edición"""
        return f"Revista: {self.titulo}, Autor: {self.autor}, Edición: {self.edicion}"