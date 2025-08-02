class Playlist:
    def __init__(self, nome, musicas):
        self.nome = nome
        self.musicas = musicas

    def __len__(self):
        return len(self.musicas)
    
    def __setitem__(self, pos, valor):
        self.musicas.insert(pos, valor) #insert pra inserir algo em lugar espeífico

    def __getitem__(self, pos):
        return self.musicas[pos]

sj = Playlist('São João', ['aaaa', 'bbbbb', 'ccccc'])

print(len(sj))
print(sj[1])
print(sj.musicas[2])