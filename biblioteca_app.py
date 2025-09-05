from Material_base import Materiales
from Libro import Libro
from Revista import Revista
from Periodico import Periodico

class Biblioteca:
    def __init__(self):
        self.materiales = []
    
    def agregar_material(self, material):
        self.materiales.append(material)
    
    def mostrar_catalogo(self):
        total = 0
        print("\n=== Catálogo de la Biblioteca ===")
        for material in self.materiales:
            print(f"{Materiales.descripcion()} - Precio: ${Materiales.get_precio():,}")
            total += Materiales.get_precio()
        print(f"\nValor total del catálogo: ${total:,}")

def main():
    biblioteca = Biblioteca()
    
    # Crear materiales
    libro1 = Libro("Don Quijote", "Miguel de Cervantes", 15000, 863)
    libro2 = Libro("Muerte anunciada", "Gabriel García Márquez", 12000, 144)
    revista1 = Revista("National Geographic", "Various", 5000, "Edición 123")
    revista2 = Revista("Tvgrama", "Varios", 3000, "Edición 456")
    periodico1 = Periodico("El Mercurio", "Varios", 1000, "04/09/2025")
    periodico2 = Periodico("La Cuarta", "Varios", 800, "04/09/2025")
    
    # Modificar precios
    libro1.set_precio(18000)
    periodico2.set_precio(900)
    
    # Agregar materiales
    materiales = [libro1, libro2, revista1, revista2, periodico1, periodico2]
    for material in materiales:
        biblioteca.agregar_material(material)
    
    # Mostrar catálogo
    biblioteca.mostrar_catalogo()

if __name__ == "__main__":
    main()