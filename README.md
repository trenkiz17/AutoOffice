# AutoOffice · Automação de escritório

Padronize campos, retire duplicatas e revise o resultado antes de baixar o CSV.

[Abrir demonstração](https://trenkiz17.github.io/portifolio/apps/AutoOffice/) · [Baixar ZIP](https://github.com/trenkiz17/AutoOffice/archive/refs/heads/main.zip) · [Portfólio](https://trenkiz17.github.io/portifolio/)

![Tela inicial de AutoOffice](painel.webp)

## Teste rápido

Extraia o ZIP e abra `index.html` no navegador. Processe a amostra com linhas repetidas. Compare as contagens e confira o CSV exportado.

## Arquivos e planilhas

A prévia processa CSV em UTF-8 com campos entre aspas, inclusive quebras de linha. A saída usa ponto e vírgula e protege textos que começam com operadores de fórmulas. Converta XLSX em CSV antes de abrir. Limites de 2 MB, 50 mil registros e 250 colunas.

No terminal com Python 3.11+, revise o plano antes de criar uma pasta de cópias.

```sh
python organizar.py "entrada" "saida"
python organizar.py "entrada" "saida" --copiar
```

Use uma pasta de destino nova ao lado da origem. A ferramenta considera apenas arquivos diretos, ignora links simbólicos e nomes iniciados por ponto e gera relatorio.json. Não move nem remove os originais.


## Estrutura

- `app.js` contém as regras da aplicação e eventos da interface.
- `ui.js` e `ui.css` oferecem funções visuais, formatação e tema.
- `index.html` reúne os controles da tela. Use **Imprimir / PDF** para abrir o diálogo de impressão.

A demonstração é individual e usa dados fictícios. Utilize exemplos sem dados pessoais. O armazenamento do navegador, quando usado, depende da origem e das configurações locais. Limpar os dados do site apaga esses registros.

Projeto educacional de [Leonardo Barbosa Silva](https://github.com/trenkiz17).

## Teste de interface

Com Python 3.11 ou superior e um ambiente virtual, execute na raiz do projeto. O teste usa uma sessão descartável do Chromium.

```sh
python -m pip install playwright
python -m playwright install chromium
python test_ui.py
```
