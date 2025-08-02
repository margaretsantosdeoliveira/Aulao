"""Crie uma classe base Veiculocom o método deslocar(), que exibe"O veículo está se deslocando"
Implemente três aulas filhas:
Carro: Sobrescreve deslocar()para exibir"O carro está dirigindo na estrada"
Barco: Sobrescreve deslocar()para exibir"O barco está navegando na água"
Avião: Sobrescreve deslocar()para exibir"O avião está voando no céu"
Crie uma lista de veículos no bloco principal e execute o método deslocar() para cada um."""

class Veiculo():
    def deslocar(self):
        print("O veículo está se deslocando")

class Carro(Veiculo):
    def deslocar(self):
        print("O carro está dirigindo na estrada")

class Barco(Veiculo):
    def deslocar(self):
        print("O barco está navegando na água")

class Aviao(Veiculo):
    def deslocar(self):
        print("O avião está voando no céu")

veiculo = Veiculo()
veiculo.deslocar()

if __name__ == "__main__":
    lista_veiculos = [Carro(), Barco(), Aviao()]
    print(lista_veiculos)
    
    for veiculos in lista_veiculos:
        veiculo.deslocar()
