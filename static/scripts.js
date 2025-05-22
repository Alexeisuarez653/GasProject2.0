// Cálculo parA los tanqu
function actualizarTotalesTanques() {
    const t10 = parseInt(document.getElementById("t10").value) || 0;
    const t20 = parseInt(document.getElementById("t20").value) || 0;
    const t30 = parseInt(document.getElementById("t30").value) || 0;
  
    const totalTanques = t10 + t20 + t30;
    const totalKg = (t10 * 10) + (t20 * 20) + (t30 * 30);
  
    document.getElementById("totalTanques").innerText = totalTanques;
    document.getElementById("totalKg").innerText = totalKg;
  }
  

  function actualizarTotalCambio() {
    const billetes = parseInt(document.getElementById("billetes").value) || 0;
    const monedas10_5 = parseInt(document.getElementById("monedas_10_5").value) || 0;
    const monedas1_2 = parseInt(document.getElementById("monedas_1_2").value) || 0;
  
    const totalCambio = billetes + monedas10_5 + monedas1_2;
  
    document.getElementById("totalCambio").innerText = totalCambio;
  }
  
  // Eventos
  document.getElementById("t10").addEventListener("input", actualizarTotalesTanques);
  document.getElementById("t20").addEventListener("input", actualizarTotalesTanques);
  document.getElementById("t30").addEventListener("input", actualizarTotalesTanques);
  
  document.getElementById("billetes").addEventListener("input", actualizarTotalCambio);
  document.getElementById("monedas_10_5").addEventListener("input", actualizarTotalCambio);
  document.getElementById("monedas_1_2").addEventListener("input", actualizarTotalCambio);
  
  document.getElementById("guardarBtn").addEventListener("click", function () {
    const t10 = parseInt(document.getElementById("t10").value) || 0;
    const t20 = parseInt(document.getElementById("t20").value) || 0;
    const t30 = parseInt(document.getElementById("t30").value) || 0;
  
    const billetes = parseInt(document.getElementById("billetes").value) || 0;
    const monedas10_5 = parseInt(document.getElementById("monedas_10_5").value) || 0;
    const monedas1_2 = parseInt(document.getElementById("monedas_1_2").value) || 0;
    const totalTanques = t10 + t20 + t30;
    const totalKg = (t10 * 10) + (t20 * 20) + (t30 * 30);
    const totalCambio = billetes + monedas10_5 + monedas1_2;
  
  });
  // Ocultar el mensaje de la pantalla después de 3 segundos
window.addEventListener("DOMContentLoaded", () => {
  const flashMessage = document.getElementById("flash-message");
  if (flashMessage) {
    setTimeout(() => {
      flashMessage.style.display = "none";
    }, 3000); // 3 seg
  }
});
