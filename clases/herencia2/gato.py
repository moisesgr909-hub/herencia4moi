from clases.herencia1.animal import Animal

class Gato(Animal):
    def __init__ (self, nombre, edad, velocidad):
        super().__init__(nombre,edad)
        self.velocidad=velocidad
        
    def __str__(self):
        return super().__str__()+""+str(self.velocidad)
    
    def maullar(self):
        print("el gato esta maullando")