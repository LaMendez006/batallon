
namespace BatallonInfanteria.classes
{
    public class Peloton
    {
        public string Nombre { get; set; }
        public string Comandante { get; set; }
        public TipoPeloton Tipo { get; set; }
        public List<Escuadra> Escuadras { get; set; } = new List<Escuadra>();

        public static int MaxEscuadras = 3;

        public Peloton(string nombre, string comandante, TipoPeloton tipo)
        {
            Nombre = nombre;
            Comandante = comandante;
            Tipo = tipo;
        }

        public void AgregarEscuadra(Escuadra e)
        {
            if (Escuadras.Count < MaxEscuadras)
                Escuadras.Add(e);
        }

        public void RemoverEscuadra(string nombre)
        {
            Escuadras.RemoveAll(e => e.Nombre == nombre);
        }

        public int ContarEscuadras()
        {
            return Escuadras.Count;
        }

        public int ContarSoldados()
        {
            return Escuadras.Sum(e => e.ContarSoldados());
        }

        public bool Completo()
        {
            return Escuadras.Count == MaxEscuadras;
        }

        public static void CambiarMaximo(int nuevo)
        {
            MaxEscuadras = nuevo;
        }
    }
}
