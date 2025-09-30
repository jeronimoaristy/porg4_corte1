from trayecto import Trayecto   

class Transporte:
    def __init__(self, tipo, placa):
        self.tipo = tipo              
        self.placa = placa            
        self.trayectos: list[Trayecto] = []  

    def agregar_trayecto(self, trayecto: Trayecto):
        self.trayectos.append(trayecto)

    def total_recaudado(self):
        total = 0
        for t in self.trayectos:
            total += t.total_recaudado()
        return total

