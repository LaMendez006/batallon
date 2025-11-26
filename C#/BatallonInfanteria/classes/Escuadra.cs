

namespace BatallonInfanteria.classes
{
    public class Escuadra
    {
        public string Nombre { get; set; }
        public int Numero { get; set; }
        public TipoEscuadra Tipo { get; set; }
        public List<Soldado> Soldados { get; set; } = new List<Soldado>();
        public static int MaxSoldados = 10;

        public Escuadra(string nombre, int numero, TipoEscuadra tipo)
        {
            Nombre = nombre;
            Numero = numero;
            Tipo = tipo;
        }

        public void AgregarSoldado(Soldado s)
        {
            if (Soldados.Count < MaxSoldados)
                Soldados.Add(s);
        }

        public void RemoverPorNombre(string nombre)
        {
            Soldados.RemoveAll(s => s.Nombre == nombre);
        }

        public int ContarSoldados()
        {
            return Soldados.Count;
        }

        public bool TieneCapacidad()
        {
            return Soldados.Count < MaxSoldados;
        }

        public List<Soldado> Aptos()
        {
            return Soldados.Where(s => s.EsAptoParaMision()).ToList();
        }

        public static void CambiarMaximo(int nuevo)
        {
            MaxSoldados = nuevo;
        }
    }
}
