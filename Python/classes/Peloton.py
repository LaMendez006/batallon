from enums import TipoPeloton

class Peloton:
    maxEscuadras= 3

    def __init__(self, nombre, comandante,tipo: TipoPeloton):
        self.nombre = nombre 
        self.comandante =comandante
        self.tipo = tipo
        self.escuadras=[]

        def agregarEscuadra(self, esc):
            if len (self.escuadras)< Peloton.maxEscuadras:
                self.escuadras.append(esc)

        def contarEscuadras(self):
            return len(self.escuadras)
        
        def contarTotalSoldados(self):
            return sum(e.contarSoldados() for e in self.escuadras)
        