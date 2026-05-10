document.addEventListener('DOMContentLoaded', function() {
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
});