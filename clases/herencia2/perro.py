from clases.herencia1.animal import Animal

class Perro(Animal):
    
    def __init__(self,nombre,edad,fuerzaMordida):
        super().__init__(nombre,edad)
        self.fuerzaMordida=fuerzaMordida
        
    def __str__(self):
        return super().__str__()+""+str(self.fuerzaMordida)
    
    def ladrar(self):
        print("el perro esta ladrando")