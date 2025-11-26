from classes.Soldado import Soldado
from classes.Escuadra import Escuadra
from classes.Peloton import Peloton
from classes.Batallon import Batallon
from enums.RangoSoldado import RangoSoldado
from enums.TipoEscuadra import TipoEscuadra
from enums.TipoPeloton import TipoPeloton
from enums.TipoBatallon import TipoBatallon

def menu():
    soldados = []
    escuadras = []
    pelotones = []
    batallones = []

    while True:
        print("\n1 Crear Soldado\n2 Crear Escuadra\n3 Crear Peloton\n4 Crear Batallon\n5 Mostrar Batallones\n0 Salir")
        op = input("Opción: ").strip()
        if op == "1":
            nombre = input("Nombre: ")
            edad = int(input("Edad: "))
            estado = input("Estado (APTO/HERIDO): ")
            s = Soldado(nombre, edad, estado)
            print("1.RECLUTA 2.SOLDADO 3.CABO 4.SARGENTO 5.TENIENTE")
            r = int(input("Rango: "))
            s.asignar_rango(list(RangoSoldado)[r-1])
            soldados.append(s)
            print("Creado:", s.descripcion())
        elif op == "2":
            nombre = input("Nombre escuadra: ")
            numero = int(input("Número: "))
            print("1.INFANTERIA 2.RECONOCIMIENTO 3.APOYO")
            t = int(input("Tipo: "))
            e = Escuadra(nombre, numero, list(TipoEscuadra)[t-1])
            escuadras.append(e)
            print("Escuadra creada.")
        elif op == "3":
            nombre = input("Nombre peloton: ")
            comandante = input("Comandante: ")
            print("1.ASALTO 2.ENTRENAMIENTO 3.APOYO")
            t = int(input("Tipo: "))
            p = Peloton(nombre, comandante, list(TipoPeloton)[t-1])
            pelotones.append(p)
            print("Peloton creado.")
        elif op == "4":
            nombre = input("Nombre batallon: ")
            ubicacion = input("Ubicacion: ")
            print("1.LIGERO 2.MECANIZADO 3.AEROTRANSPORTADO")
            t = int(input("Tipo: "))
            b = Batallon(nombre, ubicacion, list(TipoBatallon)[t-1])
            batallones.append(b)
            print("Batallon creado.")
        elif op == "5":
            for b in batallones:
                print(b.generar_reporte_resumen(), "\n---")
        elif op == "0":
            break
        else:
            print("Opción inválida.")

if _name_ == "_main_":
    menu()