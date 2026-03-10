from clases.herencia1.animal import Animal

class Pez(Animal):
    def __init__(self,nombre,edad,aletas):
        super().__init__(nombre,edad)
        self.aletas = aletas 
        
    def __str__(self):
        return super().__str__()+""+str(self.aletas)
    
    def nadar(self):
        print("el pez esta nadando")