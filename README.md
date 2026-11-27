# Jogo da Cobrinha — A3

Projeto acadêmico da UC **Algoritmo de Programação**, desenvolvido em Python com Pygame para a EXPO UNICURITIBA 2026/2.

**Professor:** Allan Ferrari

## Autores

- Walter Matias Wetzstein
- Fabio Hiago Ribeiro

## Jogar no navegador

Acesse: **https://walterwetzstein.github.io/a3-jogo-da-cobrinha/**

A versão web funciona sem instalar nada, com teclado (WASD ou setas), botões no celular e gestos no tabuleiro. Espaço pausa ou continua; Esc pausa. Há pontuação, recorde salvo no navegador e tratamento de vitória ao preencher o tabuleiro. O jogo pausa ao trocar de aba.

Os arquivos da versão web estão em `docs/` e usam HTML, CSS e JavaScript. A versão original em Python continua disponível em `main.py`.

## Como executar a versão Python

Instale o Python 3 e, no terminal dentro da pasta do projeto, execute:

```bash
python -m venv .venv
```

Ative o ambiente virtual:

```bash
# Linux / macOS
source .venv/bin/activate

# Windows (PowerShell)
.venv\Scripts\Activate.ps1
```

Instale a dependência e inicie o jogo:

```bash
python -m pip install -r requirements.txt
python main.py
```

## Controles

| Tecla | Ação |
| --- | --- |
| W | Subir |
| A | Esquerda |
| S | Descer |
| D | Direita |
| Espaço | Reiniciar após perder |
| Esc | Sair |

## Funcionamento

A cobra cresce ao coletar o alimento vermelho. Atravessar uma borda leva ao lado oposto do tabuleiro; colidir com o próprio corpo encerra a rodada. O jogo usa uma tela lógica de 1280 × 720 pixels, células de 40 pixels e movimento a cada 0,1 segundo.

O arquivo `main.py` contém o código da versão Python. O código aplica listas, tuplas, dicionários, funções, condicionais, repetição e tratamento de eventos.

## Limitações da versão Python

Não há placar nem níveis de dificuldade. O preenchimento completo do tabuleiro ainda precisa de tratamento de vitória, pois o sorteio de alimento procura uma célula livre.

## Verificação da versão web

Com Node.js instalado:

```bash
node --test tests/engine.test.cjs
```
