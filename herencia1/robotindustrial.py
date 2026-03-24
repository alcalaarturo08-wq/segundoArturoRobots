class Robotindustrial(object):
    def __init__(self,nombre,codigo,numeroEjes,estado):
        self.nombre=nombre
        self.codigo=codigo
        self.numeroEjes=numeroEjes
        self.estado=estado
    def __str__(self):
        return self.nombre+" "+self.codigo+", "+str(self.numeroEjes)+", "+self.estado
    def iniciar(self):
        print("iniziando unidad")
    def detener(self):
        print("detener procesador ")
    def mostrarInformacion(self):
        print("informando a central")
        print("comunicacion exitosa")