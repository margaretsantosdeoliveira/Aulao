import csv
from models.pessoa import Pessoa

with open("./list_cliente.csv") as csvfile:
    spamreader = csv.reader(csvfile, delimiter=',')

    for idx, row in enumerate(spamreader):
        if idx == 0:
            continue
        print(row)
        pessoa = Pessoa(row[0])
        print(pessoa.nome_completo)
        print(pessoa.primeiro_nome)
        print(pessoa.segundo_nome)
        break

