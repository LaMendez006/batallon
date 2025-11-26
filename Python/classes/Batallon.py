from enums import TipoBatallon

class Batallon:
    codigo_OTAN= "N/A"

    def __init__(self, nombre, ubicacion, tipo: TipoBatallon):
        self.nombre = nombre 
        self.ubicacion =ubicacion
        self.tipo = tipo

        def agregarPeloton(self, p):
            self.pelotones.append(p)

        def contarPelotones(self):
            return len(self.pelotones)


        def contarTotalSoldados(self):
            return sum(p.contarTotalSoldados() for p in self.pelotones)

        def reporte(self):
            return f"Barallon {self.nombre} -{ self.ubicacion} - {self.tipo.name}"
        
        def descripcion(self):
            return f"Soldado {self.nombre}, Rango: {self.rango.name}, Salud: {self.estadoSalud}, Edad: {self.edad}"
