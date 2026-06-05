from veículo import Veículo

class Moto(Veículo):
    def __init__(self, marca, modelo, tipo):
        super().__init__(marca, modelo)
        self.tipo = tipo
    
    def __str__(self):
        return f"{super().__str__()}\nTipo: {self.tipo}\n"