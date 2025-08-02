class Animal:
    def __init__(self, nome, habitat, habito_alimentar):
        self.nome = nome
        self.habitat = habitat
        self.habito_alimentar = habito_alimentar

    def mover(self):
        print(f'O {self.nome} está se movendo')
class Cachorro(Animal):
    def latir(self):
        print('Au au!')

caramelo = Cachorro('triago', 'domestico', 'carnívoro')
print(caramelo.nome, caramelo.habitat, caramelo.habito_alimentar)
caramelo.mover()