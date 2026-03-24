from herencia1.robotindustrial import Robotindustrial
class Robotpickandplace(Robotindustrial):
    def __init__(self, nombre, codigo, numeroEjes, estado, capacidadcarga):
        super().__init__(nombre, codigo, numeroEjes, estado)
        self.capacidadcarga=capacidadcarga
    def __str__(self):
        return super().__str__()+", "+str(self.capacidadcarga)+"kg"
    def moverObjeto(self):
        print("El robot esta moviendo un objeto")