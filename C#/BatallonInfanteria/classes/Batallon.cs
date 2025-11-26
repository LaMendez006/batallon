

namespace BatallonInfanteria.classes
{
    public class Batallon
    {
        public string Nombre { get; set; }
        public string Ubicacion { get; set; }
        public TipoBatallon Tipo { get; set; }
        public List<Peloton> Pelotones { get; set; } = new List<Peloton>();

        public static string CodigoOTAN = "N/A";

        public Batallon(string nombre, string ubicacion, TipoBatallon tipo)
        {
            Nombre = nombre;
            Ubicacion = ubicacion;
            Tipo = tipo;
        }

        public void AgregarPeloton(Peloton p)
        {
            Pelotones.Add(p);
        }

        public void RemoverPeloton(string nombre)
        {
            Pelotones.RemoveAll(p => p.Nombre == nombre);
        }

        public int ContarPelotones()
        {
            return Pelotones.Count;
        }

        public int ContarSoldados()
        {
            return Pelotones.Sum(p => p.ContarSoldados());
        }

        public string Resumen()
        {
            return $"{Nombre} | {Ubicacion} | {Tipo} | Pelotones: {ContarPelotones()} | Soldados: {ContarSoldados()}";
        }

        public static void CambiarCodigo(string nuevo)
        {
            CodigoOTAN = nuevo;
        }
    }
}
