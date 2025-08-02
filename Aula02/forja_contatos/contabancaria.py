"""Crie uma classe ContaBancariaque tenha os atributos titular( str ), saldo( float ) e os métodos depositar(valor), sacar(valor)e exibir_saldo().

O método depositardeve aumentar o saldo pelo valor informado.
O método sacardeve diminuir o saldo pelo valor informado, apenas se houver saldo suficiente. Caso contrário, exiba uma mensagem de saldo insuficiente.
O método exibir_saldodeve imprimir o saldo atual da conta.
Crie duas instâncias da classe ContaBancariae teste todos os métodos."""

class ContaBancaria:
    def __init__(self, titular, saldo):
        self.titular = titular
        self.saldo = saldo

    def depositar(self, valor):  # Corrigido o nome do método
        if valor > 0:
            self.saldo += valor
            print(f'Depósito de R$ {valor:.2f} realizado com sucesso.')
        else:
            print('Valor inválido. Informe um valor positivo.')

    def sacar(self, valor):
        if valor <= 0:
            print("Valor de saque inválido. Por favor, informe um valor positivo.")
            return
        if self.saldo >= valor:
            self.saldo -= valor
            print(f"Saque de R$ {valor:.2f} realizado com sucesso.")
        else:
            print(f"Saldo insuficiente. Você tentou sacar R$ {valor:.2f}, mas só tem R$ {self.saldo:.2f}.")

    def exibir_saldo(self):
        print(f"Saldo atual da conta de {self.titular}: R$ {self.saldo:.2f}\n")

# Criando a conta e testando os métodos
contaMargo = ContaBancaria("Margo Santos", 1000)
contaMargo.exibir_saldo()

contaMargo.sacar(50)
contaMargo.exibir_saldo()

contaMargo.depositar(2000)
contaMargo.exibir_saldo()