from enums import RangoSoldado

class Soldado:
    edadMinimaServicio= 18

    def __init__(self, nombre, edad, estadoSalud):
        self.nombre = nombre 
        self.edad =edad
        self.estadoSalud = estadoSalud
        self.rango=RangoSoldado.RECLUTA

        def entrenar(self):
            return f"{self.nombre} esta entrenando"
        
        def asignarRango(self, nuevoRango):
            self.rango = nuevoRango

        def marcarHerido(self):
            self.estadoSalud = "HERIDO"

        def esApto(self):
            return self.edad >= Soldado.edadMinimaServicio and self.estadoSalud.upper() =="APTO"
        
        def descripcion(self):
            return f"Soldado {self.nombre}, Rango: {self.rango.name}, Salud: {self.estadoSalud}, Edad: {self.edad}"
        
        @staticmethod
        def cambiarEdadMinima(nueva):
            Soldado.edadMinimaServicio = nueva