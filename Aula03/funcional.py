"""Crie uma classe Funcionariocom atributos cod, nome e salário. Atenção às regras de negócio:

O salário é um atributo privado, mas deve ser informado no momento da criação da instância.
Quando o salário for alterado, não é possível definir um valor menor que o salário atual;
Implemente o método aumentar_salario(percentual)que aumenta o salário do funcionário com base em uma porcentagem fornecida;
A aula deve manter um histórico dos aumentos aplicados em uma lista. Cada aumento deve ser armazenado com o percentual aplicado e o novo salário após o aumento.
Um método exibir_informacoes()deve imprimir os dados do funcionário ( nome, cod, salario atual) e o histórico de aumentos."""
class Funcionario:
    def __init__(self, cod, nome, salario):
        self.cod = cod
        self.nome = nome
        self.__salario = salario
        self.__historico=[]
        
    def aumentar_salario(self, percentual):
            if percentual < 0:
                self.__salario = self.__salario+((self.__salario/100)*percentual)
                self.__historico.append((self.__salario/100)*percentual)

    def exibir_informacoes(self):
         print(f'Nome: {self.nome}\n COD: {self.cod}\nSalario Atual: {self.__salario}\n Historico de incrementos salariais:{self.__historico}')
        

