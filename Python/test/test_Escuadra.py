from BatallonInfanteria.classes.Escuadra import Escuadra
from BatallonInfanteria.classes.Soldado import Soldado
from BatallonInfanteria.enums.TipoEscuadra import TipoEscuadra


def testAgregarSoldado():
    e= Escuadra("Alpha", 1, TipoEscuadra.INFANTERIA)
    s= Soldado("Carlos", 25, "APTO")
    e.agregarSoldados(s)
    assert e.contarSoldados()==1

    