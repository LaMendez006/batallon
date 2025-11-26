from enums import TipoEscuadra

class Escuadra:
    maxSoldados=10

    def __init__(self, nombre, numero, tipo: TipoEscuadra):
        self.nombre = nombre 
        self.numero =numero
        self.tipo = tipo
        self.soldados=[]

        def agregarSoldado(self, s):
            if len(self.soldados)< Escuadra.maxSoldados:
                self.soldados.append(s)

        def removerPorNombre(self, nombre):
            self.soldados = [s for s in self.soldados if s.nombre != nombre]
       
        def contarSoldados(self):
            return len(self.soldados)

        def aptos(self):
            return (s for s in self.soldados if s.esApto())
        
    
        @staticmethod
        def cambiarMax(n):
            Escuadra.maxSoldados = n