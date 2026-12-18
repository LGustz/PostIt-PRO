# PostIt Pro — versão inicial

Aplicativo desktop local para Windows, com painel de gerenciamento, até sete janelas flutuantes, abas de anotação e mini planilhas, salvamento automático em JSON e exportação CSV.

## Instalação (PowerShell)

```powershell
cd caminho\para\PostItPro
py -3.14 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
python main.py
```

Se o Python 3.14 ainda não for suportado por alguma dependência no seu ambiente, utilize Python 3.12 ou 3.13.

## Dados

O arquivo `postits.json` é criado automaticamente na pasta de dados do usuário do Windows, dentro de `AppData\Roaming\PostItPro` (o caminho exato depende do perfil do Windows). Se o JSON estiver corrompido, ele é preservado com sufixo `.corrupted.json` e o aplicativo inicia com uma estrutura vazia.

## Estrutura

- `main.py`: inicialização.
- `core/storage.py`: leitura e gravação JSON.
- `core/window_manager.py`: limite, criação e restauração das janelas.
- `components/main_window.py`: painel principal.
- `components/floating_window.py`: janela adesiva, abas e controles.
- `components/note_editor.py`: editor de texto.
- `components/spreadsheet.py`: grade editável e exportação CSV.
- `features/themes.py`: tema monocromático em branco, preto e tons de cinza.

## Escopo desta versão

Esta é a primeira base funcional: janelas flutuantes, movimentação/redimensionamento nativos, always-on-top, minimização, cor de fundo, abas de texto e planilha, persistência e CSV. Fórmulas, exportação XLSX, grupos, backup, pesquisa e bandeja do sistema ficam para as próximas etapas.
