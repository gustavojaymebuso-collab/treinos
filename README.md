# Híbrido Premium — Streamlit

Aplicativo pessoal para acompanhar musculação, corrida, recuperação e evolução.

## Estrutura

```text
hibrido-premium-streamlit/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── .streamlit/
│   └── config.toml
└── static/
    ├── index.html
    ├── hibrido-v2.html
    ├── manifest.webmanifest
    ├── sw.js
    ├── icon.svg
    ├── icon-192.png
    └── icon-512.png
```

## Como funciona

O `app.py` é a entrada Python exigida pelo Streamlit. A interface original do Híbrido é um aplicativo web interativo em HTML, CSS e JavaScript. Em vez de reescrever dezenas de milhares de linhas de interface e lógica em widgets Streamlit — o que poderia remover recursos e alterar a experiência — o Python habilita o serviço de arquivos estáticos do Streamlit e abre `static/index.html` no mesmo domínio HTTPS.

Isso mantém a interface em tela inteira no celular, sem colocá-la dentro de um iframe. Também permite que `localStorage`, `IndexedDB`, o manifesto PWA e o service worker funcionem no endereço estável do app.

## Publicar no GitHub e Streamlit Community Cloud

1. Crie um repositório no GitHub. Pode ser público ou privado, desde que a conta do Streamlit tenha acesso.
2. Envie **todo o conteúdo desta pasta**, incluindo `app.py`, `requirements.txt`, `.streamlit/` e `static/`. Não envie somente o arquivo Python.
3. Acesse <https://share.streamlit.io/> e conecte sua conta GitHub.
4. Clique em **Create app** e escolha o repositório, a branch (normalmente `main`) e o arquivo principal `app.py`.
5. No campo **App URL**, escolha o nome desejado para o subdomínio `SEU-NOME.streamlit.app`.
6. Clique em **Deploy**. Depois de publicado, abra o endereço pelo navegador do celular.

A cada atualização enviada ao GitHub, o Streamlit Community Cloud detecta as alterações e atualiza o aplicativo.

## Como levar seus registros antigos

O armazenamento local do navegador é separado por domínio. Antes de migrar, abra a versão antiga do Híbrido e use **Dados → Backup & Exportação → Baixar JSON**. Depois que a versão Streamlit estiver publicada, entre em **Dados** e importe esse JSON.

Faça a migração antes de começar a registrar novos treinos na versão online, para evitar manter dois históricos separados.

## Salvamento e limites

- Os registros continuam sendo salvos no próprio aparelho/navegador por `localStorage` e `IndexedDB`.
- Fechar a aba e voltar ao mesmo endereço no mesmo navegador deve preservar os dados.
- O armazenamento do navegador não sincroniza automaticamente entre celular e computador, nem entre navegadores diferentes.
- Limpar os dados/cache do site, usar navegação anônima ou trocar de aparelho pode remover ou deixar os registros inacessíveis. Exporte backups JSON periodicamente.
- O Streamlit Community Cloud hospeda o aplicativo; **esta versão não grava os treinos em um banco de dados na nuvem**. Para sincronização real entre dispositivos, será necessário adicionar autenticação e um banco persistente externo (por exemplo, Supabase).

## Executar localmente

Requer Python e pip instalados.

```bash
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
streamlit run app.py
```

O navegador será aberto no endereço local indicado pelo Streamlit.

## Observação sobre o domínio

O Streamlit Community Cloud disponibiliza um endereço no formato `nome-escolhido.streamlit.app`. Não é um domínio personalizado como `meusite.com`; esse tipo de domínio exige configuração adicional em um serviço que ofereça domínios próprios.
