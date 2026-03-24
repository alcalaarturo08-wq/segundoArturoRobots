from herencia1.robotindustrial import Robotindustrial
class Robotsodador(Robotindustrial):
    def __init__(self, nombre, codigo, numeroEjes, estado, tiposoldadura):
        super().__init__(nombre, codigo, numeroEjes, estado)
        self.tiposoldadura=tiposoldadura 
    def __str__(self):
        return super().__str__()+""+self.tiposoldadura
    def soldar(self):
        print("El robot esta realizando soldadura ")