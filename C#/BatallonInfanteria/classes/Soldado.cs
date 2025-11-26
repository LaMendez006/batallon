
namespace BatallonInfanteria.classes
{
    public class Soldado
    {
        public string Nombre { get; set; }
        public int Edad { get; set; }
        public RangoSoldado Rango { get; set; }
        public string EstadoSalud { get; set; }

        public static int EdadMinimaServicio = 18;

        public Soldado(string nombre, int edad, string estadoSalud)
        {
            Nombre = nombre;
            Edad = edad;
            EstadoSalud = estadoSalud;
            Rango = RangoSoldado.RECLUTA;
        }

        public void Entrenar()
        {
            Console.WriteLine($"{Nombre} está entrenando");
        }

        public void AsignarRango(RangoSoldado nuevoRango)
        {
            Rango = nuevoRango;
        }

        public void MarcarComoHerido()
        {
            EstadoSalud = "HERIDO";
        }

        public bool EsAptoParaMision()
        {
            return Edad >= EdadMinimaServicio && EstadoSalud.ToUpper() == "APTO";
        }

        public string Descripcion()
        {
            return $"{Nombre} | {Rango} | {EstadoSalud} | {Edad}";
        }

        public static void CambiarEdadMinima(int nuevaEdad)
        {
            EdadMinimaServicio = nuevaEdad;
        }
    }
}