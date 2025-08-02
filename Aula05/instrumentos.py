"""Crie uma classe base Instrumentocom um método tocar(), que exibe uma mensagem genérica como"Tocando um instrumento"
Implemente três aulas filhas:
Violao: Sobrescreva tocar()para exibir"Tocando violão"
Piano: Sobrescreva tocar()para exibir"Tocando piano"
Bateria: Sobrescreva tocar()para exibir"Tocando bateria"
No bloco principal, crie uma lista de objetos de cada tipo de instrumento e chame o método tocar()para cada um."""


class Instrumento():
    def tocar(self):
        print("Tocando um instrumento")

class Violao(Instrumento):
    def tocar(self):
        print("Tocando violão")

class Piano(Instrumento):
    def tocar(self):
        print("Tocando piano")

class Bateria(Instrumento):
    def tocar(self):
        print("Tocando bateria")

instrumento = Instrumento()
instrumento.tocar()

if __name__ == "__main__":
    lista_instrumentos = [Violao(), Piano(), Bateria()]
    print(lista_instrumentos)
    
    for instrumento in lista_instrumentos:
        instrumento.tocar()