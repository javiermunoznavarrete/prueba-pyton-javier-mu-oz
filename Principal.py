from Material_base import Materiales
from Biblioteca import Biblioteca
from Libro import Libro
from Revista import Revista
from Periodico import Periodico

def main():
    # Crear instancia de la biblioteca
    biblioteca = Biblioteca()
    
    # Crear materiales
    Quijote = Libro("Don Quijote", "Miguel de Cervantes", 15000, 863)
    Muerte_anunciada = Libro("Muerte anunciada", "Gabriel García Márquez", 12000, 144)
    National = Revista("National Geographic", "Various", 5000, "Edición 123")
    Tvgrama = Revista("Tvgrama", "Varios", 3000, "Edición 456")
    Mercurio = Periodico("El Mercurio", "Varios", 1000, "04/09/2025")
    Cuarta = Periodico("La Cuarta", "Varios", 800, "04/09/2025")
    
    # Modificar precio usando setter
    Quijote.set_precio(18000)
    Cuarta.set_precio(900)
    
    # Agregar materiales a la biblioteca
    biblioteca.agregar_material(Quijote)
    biblioteca.agregar_material(Muerte_anunciada)
    biblioteca.agregar_material(National)
    biblioteca.agregar_material(Tvgrama)
    biblioteca.agregar_material(Mercurio)
    biblioteca.agregar_material(Cuarta)
    
    # Mostrar catálogo
    biblioteca.mostrar_catalogo()

if __name__ == "__main__":
    main()