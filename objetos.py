class Nave:
    # El "constructor": define los datos necesarios al instanciar
    def __init__(self, nombre, tamano):
        self.nombre = nombre       # Atributo: Nombre de la nave
        self.vida = tamano         # Atributo: Resistencia de la nave
        self.hundido = False       # Atributo: Estado lógico inicial

    # Un "método": Comportamiento definido para el objeto
    def recibir_disparo(self):
        self.vida -= 1
        if self.vida <= 0:
            self.hundido = True
            print(f"¡El {self.nombre} ha sido hundido!")
        else:
            print(f"¡El {self.nombre} ha sido tocado! Vida restante: {self.vida}")

    def __str__(self):
        return f"Nombre: {self.nombre}, Vida: {self.vida}, Hundido: {self.hundido}"

class Casilla:
    def __init__(self, numx, numy):
        self.numx = numx
        self.numy = numy
        self.ocupado = False

    def __str__(self):
        return f"X: {self.numx}, Y: {self.numy}, Ocupado: {self.ocupado}"

    def cambiar_estado(self):
        if self.ocupado == False:
            self.ocupado = True
        else:
            self.ocupado = False

class Tablero:
    def __init__(self, casillas_x, casillas_y):
        self.casillas_x = casillas_x
        self.casillas_y = casillas_y

    def __str__(self):
        return f"X: {self.casillas_x}, Y: {self.casillas_y}"

    def contar_casillas(self):
        return self.casillas_x * self.casillas_y
