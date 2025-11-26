
namespace BatallonInfanteria.Tests
{
    [TestClass]
    public class EscuadraTest
    {
        [TestMethod]
        public void AgregarSoldadoFunciona()
        {
            var e = new Escuadra("Alpha", 1, TipoEscuadra.INFANTERIA);
            var s = new Soldado("Carlos", 25, "APTO");

            e.AgregarSoldado(s);

            Assert.AreEqual(1, e.ContarSoldados());
        }
    }
}
