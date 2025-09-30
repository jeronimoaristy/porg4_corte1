class Persona:
    def __init__(self, nombre, edad, genero):
        self.nombre = nombre
        self.edad = edad
        self.genero = genero
        self.valor_pasaje = 0  

    def descuento_edad(self):
        if self.edad < 18:
            return True
        else:
            return False


  
        