from Material_base import Materiales
class Biblioteca (Materiales):
    # Clase que gestiona la colección de materiales
    
    def __init__(self):
        self.materiales = []
    
    def agregar_material(self, material):
        # Agrega un material a la biblioteca
        self.materiales.append(material)
    
    def mostrar_catalogo(self):
        # Muestra todos los materiales y calcula el valor total
        total = 0
        print("\n=== Catálogo de la Biblioteca ===")
        for material in self.materiales:
            print(f"{material.descripcion()} - Precio: ${material.get_precio()}")
            total += material.get_precio()
        print(f"\nValor total del catálogo: ${total}")
