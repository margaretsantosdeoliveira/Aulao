class Entidade():
    def __init__(self, nome, vida, forca):
        self.nome = nome
        self.vida = vida
        self.forca = forca
        self.defesa_habilitada = False

    def atacar(self):
        return self.forca
    
    def defender(self):
        self.defesa_habilitada = True
            
    def receber_dano(self):
        if self.defesa_habilitada == True:
            dano = dano/2 
        self.vida = self.vida - dano
        print(f"Vida: {self.vida}")

        self.defesa_habilitada = False

class Personagem(Entidade):
    def usar_habilidade_especial(self):
        return self.atacar() * 2
    
class Inimigo(Entidade):
    def agir():
        import random

        valor = random.random()

        if valor > 0.5:
            #atacar
            pass
        else:
            #defender
            pass
