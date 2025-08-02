"""Crie uma classe Livrocom atributos tituloe autore um método exibir_informacoes()que imprima o título e o autor.

Crie três objetos dessa classe, cada um representando um livro diferente, e chame o método exibir_informacoes()para cada um."""

class Livro: 
    def __init__(self, titulo, autor):
        self.titulo = titulo
        self.autor = autor
    def exibir_informacoes(self):
        print(f'Título: {self.titulo}, Autor: {self.autor}')

livro1 = Livro('Dom Casmurro', 'Machado de Assis')
livro2 = Livro('Harry Potter', 'J. K. Rowling')
livro3 = Livro('A descoberta do Mundo', 'Clarice Lispector')

livro1.exibir_informacoes()
livro2.exibir_informacoes()
livro3.exibir_informacoes()
