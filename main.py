from herencia2.robotsoldador import Robotsodador
from herencia2.robotpickandplace import Robotpickandplace
def main():
    print("****************************************************************")
    Rs=Robotsodador("Robot: soldador industrial","R001",6,"activo, ","MIG")
    print(Rs)
    Rs.iniciar()
    Rs.detener()
    Rs.mostrarInformacion()
    Rs.soldar()
    print("****************************************************************")
    Rp=Robotpickandplace("Robot: Pick and Place","R002", 4, "Activo, ", 10)
    print(Rp)
    Rp.iniciar()
    Rp.detener()
    Rp.mostrarInformacion()
    Rp.moverObjeto()
if __name__ =='__main__':
    main()