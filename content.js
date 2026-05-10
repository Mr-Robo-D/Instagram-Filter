// Este código é executado DENTRO da página do Instagram

console.log("Instagram Pro da Carla: Script inteligente carregado!");

// Aplica o filtro por local ou bairro
function aplicarFiltroLocal(filtro) {
  if (!filtro) return "Digite um local";
  
  filtro = filtro.toLowerCase();
  let postsOcultos = 0;
  let postsVisiveis = 0;

  // Encontra todos os links que levam a uma publicação do Instagram
  const linksPosts = document.querySelectorAll('a[href*="/p/"]');
  const blocosUnicos = new Set();

  linksPosts.forEach(link => {
    const bloco = link.closest('article');
    if (bloco) blocosUnicos.add(bloco);
  });

  blocosUnicos.forEach(bloco => {
    let correspondeu = false;
    let localDetectado = false;

    const spans = bloco.querySelectorAll('span');
    for (let span of spans) {
      if (/, [A-Z]{2}\b/.test(span.innerText)) {
        localDetectado = true;
        const textoLocal = span.innerText.toLowerCase();

        if (textoLocal.includes(filtro)) {
          correspondeu = true;
        }
        break;
      }
    }

    if (!localDetectado) {
      if (bloco.innerText.toLowerCase().includes(filtro)) {
        correspondeu = true;
      }
    }

    if (correspondeu) {
      bloco.style.display = "";
      bloco.style.opacity = "1";
      bloco.style.border = "2px solid #42b72a";
      postsVisiveis++;
    } else {
      bloco.style.display = "none";
      postsOcultos++;
    }
  });

  console.log(`Filtro aplicado: ${postsVisiveis} visíveis, ${postsOcultos} ocultos.`);
  return `Ocultados: ${postsOcultos} posts incompatíveis.`;
}

function limparFiltro() {
  const linksPosts = document.querySelectorAll('a[href*="/p/"]');
  linksPosts.forEach(link => {
    const bloco = link.closest('article');
    if (bloco) {
      bloco.style.display = "";
      bloco.style.border = "";
      bloco.style.opacity = "";
    }
  });
}

function ordenarPorMaisRecentes() {
  const urlAtual = new URL(window.location.href);
  if (urlAtual.searchParams.get('sortBy') === 'creation_time_desc') {
    alert('Você já está em Mais Recentes!');
    return;
  }
  urlAtual.searchParams.set('sortBy', 'creation_time_desc');
  window.location.href = urlAtual.toString();
}

let filtroAtual = "";
const observer = new MutationObserver(() => {
  if (filtroAtual) {
    clearTimeout(window.filterTimeout);
    window.filterTimeout = setTimeout(() => {
      aplicarFiltroLocal(filtroAtual);
    }, 500);
  }
});

observer.observe(document.body, { childList: true, subtree: true });

chrome.runtime.onMessage.addListener((request, sender, sendResponse) => {
  if (request.action === "filterPlace") {
    filtroAtual = request.place;
    const resultado = aplicarFiltroLocal(request.place);
    sendResponse({ status: resultado });
  } else if (request.action === "sortByRecent") {
    ordenarPorMaisRecentes();
    sendResponse({ status: "Redirecionando..." });
  } else if (request.action === "clearFilter") {
    filtroAtual = "";
    limparFiltro();
    sendResponse({ status: "Filtros limpos" });
  }
});