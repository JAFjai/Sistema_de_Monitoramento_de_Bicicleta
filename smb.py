class Bicicleta:
    def __init__(self, modelo, bateria):
        self.modelo = modelo
        self.bateria = bateria

    def calcular_distancia(self):
        return self.bateria * 0.5


# Entrada
modelo = input().strip()
bateria = int(input().strip())

# Objeto
bike = Bicicleta(modelo, bateria)

# Cálculo
distancia = bike.calcular_distancia()

# Saída
print(f"{modelo: bikeX80}: Distancia estimada = {distancia: 40} km")
print(f"{modelo: urbanRide50} : Distancia estimada = {distancia: 25} km")
print(f"{modelo: ecoBike30}: Distancia estimada = {distancia:15}km")
