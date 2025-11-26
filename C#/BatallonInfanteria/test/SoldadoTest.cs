
namespace BatallonInfanteria.Tests
{
    [TestClass]
    public class SoldadoTest
    {
        [TestMethod]
        public void SoldadoEsApto()
        {
            var s = new Soldado("Camila", 19, "APTO");
            Assert.IsTrue(s.EsAptoParaMision());
        }
    }
}
