
namespace BatallonInfanteria;

class Program
{
    static void Main()
    {
        Console.WriteLine("=== Sistema Batallón Infantería (C#) ===");

        var s1 = new Soldado("Juan", 22, "APTO");
        s1.AsignarRango(RangoSoldado.SOLDADO);

        var esc = new Escuadra("Escuadra 1", 1, TipoEscuadra.INFANTERIA);
        esc.AgregarSoldado(s1);

        var pel = new Peloton("Pelotón A", "Cap. Perez", TipoPeloton.ASALTO);
        pel.AgregarEscuadra(esc);

        var bat = new Batallon("Batallón 10", "Caldas", TipoBatallon.LIGERO);
        bat.AgregarPeloton(pel);

        Console.WriteLine(bat.Resumen());
    }
}
