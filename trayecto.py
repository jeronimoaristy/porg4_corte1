from persona import Persona

class Trayecto:
    def __init__(self, origen, destino, hora_inicio, hora_fin, precio):
        self.origen = origen
        self.destino = destino
        self.hora_inicio = hora_inicio
        self.hora_fin = hora_fin
        self.precio = precio
        self.pasajeros: list[Persona] = []

    def agregar_pasajero(self, persona: Persona):
        self.pasajeros.append(persona)

    def total_recaudado(self):
        total = 0
        for p in self.pasajeros:
            if p.descuento_edad():
                total += self.precio * 0.8
            else:
                total += self.precio
        return total
