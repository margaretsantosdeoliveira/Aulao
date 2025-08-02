class Pessoa:
    def __init__(self, nome_completo):
        self.nome_completo = self.get_nome_completo(nome_completo) #para tratar o nome 
        self.primeiro_nome = self.get_primeiro_nome()
        self.segundo_nome = self.get_segundo_nome()

    def get_nome_completo(self, nome_completo):
        nomes = nome_completo.split()
        preposicoes = ["da", "de", "do", "das", "dos", "e"]

        nomes_processados = []
        for nome in nomes: 
            if nome in preposicoes:
                nomes_processados.append(nome)
                continue
            nomes_processados.append(nome.captalize())

        return ','.join(nomes_processados)


    def get_primeiro_nome(self):
        return 0
    def get_segundo_nome(self, nome_completo):
        return 0
