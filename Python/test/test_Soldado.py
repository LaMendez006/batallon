from BatallonInfanteria.classes.Soldado import Soldado
from BatallonInfanteria.enums.RangoSoldado import RangoSoldado
def testSoldadoApto():
    s= Soldado("Camila", 19, "APTO")
    assert s.esApto() is True

def testSoldadoHerido():
    s = Soldado("Juan", 23, "APTO")
    s.marcarHerido()
    assert s.estadoSalud=="HERIDO"

    