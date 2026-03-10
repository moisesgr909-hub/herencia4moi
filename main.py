from clases.herencia2.perro import Perro
from clases.herencia2.gato import Gato
from clases.herencia2.pez import Pez

def main():
    
    perro=Perro("Milla","5",455)
    gato=Gato("Cooper","3",40)
    pez=Pez("Nemo","2",4)


    
    
    print(perro) 
    perro.comer() 
    perro.ladrar()
    
    print(gato) 
    gato.comer() 
    gato.maullar()  
    
    print(pez) 
    pez.comer() 
    pez.nadar() 
    
    

    
if __name__ == '__main__': 
    main()