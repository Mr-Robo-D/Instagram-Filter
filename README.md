# 🛡️ Simulação Educacional: Instagram Filter Pro

Projeto de Cybersecurity que mostra como uma extensão de Instagram pode ser usada como isca para um ataque.

- A extensão aparenta filtrar publicações por local e ordená-las por mais recentes.
- O instalador Python cria a extensão e executa um keylogger com `pynput`.
- Logs são enviados a um bot do Telegram.

Dependências:
- `pynput`
- `requests`

Como usar:
1. Execute o instalador Python.
2. Carregue a extensão no Chrome.
3. Abra https://www.instagram.com/.
4. Use o painel para filtrar.

O que demonstra:
- Engenharia social via isca.
- Falsas utilidades no navegador.
- Exfiltração de dados em segundo plano.

Aviso:
- É apenas educativo.
- Uso malicioso é ilegal.
- Não compartilhe ou redeploy.
