class Veículo:
    def __init__(self, marca, modelo):
        self.marca = marca
        self.modelo = modelo
        self._ligado = False

    def __str__(self):
        estado = "Ligado" if self._ligado else "Desligado"
        return f"Marca: {self.marca}\nModelo: {self.modelo}\nEstado: {estado}"
    