class Animal(object):
    def __init__(self,nombre,edad):
        self.nombre = nombre
        self.edad = edad
        
    def __str__(self):
        return self.nombre + " "+str(self.edad)
    
    def comer(self):
        print("el animal esta comiendo")