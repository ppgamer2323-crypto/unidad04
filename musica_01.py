from abc import ABC, abstractmethod

class Art(ABC):
    def __init__(self, nombre, genero, popularidad):
        self.nombre = nombre
        self.genero = genero
        self.popularidad = popularidad

    @abstractmethod
    def presentarse(self):
        pass

    @abstractmethod
    def actuar(self):
        pass

    @abstractmethod
    def despedirse(self):
        pass

class Cantante(Art):
    def __init__(self, nombre, genero, popularidad, cancion_mas_popular):
        super().__init__(nombre, genero, popularidad)
        self.cancion_mas_popular = cancion_mas_popular

    def presentarse(self):
        print(f"En el festival de música se presenta el cantante {self.nombre}, del género {self.genero}.")

    def actuar(self):
        print(f"{self.nombre} canta su éxito '{self.cancion_mas_popular}' con gran energía.")

    def despedirse(self):
        print(f"{self.nombre} se despide muy agradecido por venir a verlo.")

class DJ(Art):
    def __init__(self, nombre, genero, popularidad, estilo):
        super().__init__(nombre, genero, popularidad)
        self.estilo = estilo

    def menu(self):
        print("Escribe el género del DJ que se va a presentar en el festival de música")
        print("=======================================")
        print("(1) Alternativo")
        print("(2) Mezclas")
        print("(3) Reguetón")
        print("(4) Electrónica")
        op= input("¿Qué tipo de DJ tocará?: ")
        if op=="1":
            self.estilo = "Alternativo"
        elif op == "2":
            self.estilo = "Mezclas"
        elif op == "3":
            self.estilo = "Reguetón"
        elif op == "4":
            self.estilo = "Electrónica"
        else:
            self.estilo = "Desconocido"
        print(f"El DJ que tocará será de {self.estilo}")

    def presentarse(self):
        print(f"En el festival de música se presenta el DJ {self.nombre}, especialista en {self.estilo}.")

    def actuar(self):
        print(f"El DJ {self.nombre} mezcla temas de estilo {self.estilo}, haciendo vibrar al público.")

    def despedirse(self):
        print(f"{self.nombre} se despide muy agradecido por venir a verlo.")

class Banda(Art):
    def __init__(self, nombre, genero, popularidad, integrantes):
        super().__init__(nombre, genero, popularidad)
        self.integrantes = integrantes

    def menu(self):
       print("Escribe el género de la banda que se va a presentar en el festival de música")
       print("=======================================")
       print("(1) Pop")
       print("(2) Banda")
       print("(3) K-Pop")
       print("(4) Rock")
       opcion = input("¿Qué tipo de banda tocará?: ")
       if opcion == "1":
            self.genero = "Pop"
       elif opcion == "2":
            self.genero = "Banda"
       elif opcion == "3":
            self.genero = "K-Pop"
       elif opcion == "4":
            self.genero = "Rock"
       else:
            self.genero = "Desconocido"
       print(f"El género seleccionado es {self.genero}.")

    def presentarse(self):
        print(f"En el festival de música se presenta la banda {self.nombre}, del género {self.genero}.")

    def actuar(self):
        print(f"La banda {self.nombre}, con {self.integrantes} integrantes, toca un poderoso solo de guitarra.")

    def despedirse(self):
        print(f"{self.nombre} se despide muy agradecida por venir a verla. ¡Un aplauso para sus {self.integrantes} integrantes!")


def iniciar_festival(lista):
    print("\nEl festival comienza\n")
    for artista in lista:
        artista.presentarse()
        artista.actuar()
        artista.despedirse()
    
    print(f"El festival llegó a su fin")


def main():
    print("Bienvenido al Festival de Música")

    try:
        cantidad = int(input("¿Cuántos artistas se presentarán? "))
    except ValueError:
        print("Por favor, ingresa un número válido.")
        return

    lista_artistas = []

    for i in range(cantidad):
        print(f"=== Artista #{i+1} ===")
        print("Tipo de artista: 1) Cantante  2) DJ  3) Banda")
        tipo = input("Selecciona el tipo (1-3): ")

        nombre = input("Nombre del artista: ")
        genero = input("Género musical: ")
        popularidad = input("Nivel de popularidad (1-100): ")

        if tipo == "1":
            cancion = input("Canción más popular: ")
            artista = Cantante(nombre, genero, popularidad, cancion)
        elif tipo == "2":
            estilo = input("Estilo de mezcla del DJ: ")
            artista = DJ(nombre, genero, popularidad, estilo)
            artista.menu()
        elif tipo == "3":
            try:
                integrantes = int(input("Número de integrantes de la banda: "))
            except ValueError:
                integrantes = 0
            artista = Banda(nombre, genero, popularidad, integrantes)
            artista.menu()
        else:
            print("Tipo de artista no válido. Se omitirá este registro.")
            continue

        lista_artistas.append(artista)  

    iniciar_festival(lista_artistas)

if __name__ == "__main__":
    main()



