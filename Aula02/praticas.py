class Carro:
    n_rodas = 4

    def __init__(self, modelo, motor):
        # Agora se torna obrigatório informar
        # o modelo e motor do carro
        self.modelo = modelo
        self.motor = motor

prisma = Carro('sedan', 1.2)
gol = Carro('hatch', 1.0)
fox = Carro('hatch', 1.0)

print(prisma.modelo)
print(gol.modelo)
print(fox.modelo)