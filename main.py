from clases.gato import Gato
from clases.perro import Perro
from clases.vaca import Vaca

#POLIMORFISMO: capacidad de los objetos de diferentes clases de responder al mismo metodo de forma distinta

def hacer_sonido_de_animales(animal):
    print(f"{animal.nombre} hace {animal.hacer_sonido()}")


perro = Perro("Firulais")
gato = Gato("Mishi")
vaca = Vaca("Lechera")

hacer_sonido_de_animales(perro) #guau guau

hacer_sonido_de_animales(gato) #miau miau

hacer_sonido_de_animales(vaca) #muu muu