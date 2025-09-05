class Materiales:
    #Clase costructora de materiales  
    def __init__(self, titulo, autor, precio):
        self.titulo = titulo
        self.autor = autor
        self.__precio = 0
        self.set_precio(precio)
    
    def get_precio(self):
        #Retorna el precio del material
        return self.__precio
    
    def set_precio(self, nuevo_precio):
        #Establece el precio si es mayor que 0
        if nuevo_precio > 0:
            self.__precio = nuevo_precio
    
    def descripcion(self):
        #Retorna descripción general del material
        return f"Material: Título {self.titulo}, Autor {self.autor}"