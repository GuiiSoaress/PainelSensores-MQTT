const API_URL = "http://localhost:5050/sensores";
const INTERVALO = 3000;

async function buscarSensores() {
  try {
    const res = await fetch(API_URL);
    const dados = await res.json();

    ["temperatura", "umidade", "pressao", "umidade_solo", "co2"].forEach(chave => {
      const el = document.getElementById(chave);
      if (el && dados[chave] !== undefined) {
        el.textContent = parseFloat(dados[chave]).toFixed(2);
      }
    });

  } catch (err) {
    console.error("Erro ao buscar dados:", err);
  }
}

setInterval(buscarSensores, INTERVALO);
buscarSensores();