 # Projeto de Modelagem de Rede de Transporte
 
## Informações Acadêmicas

**Participantes do grupo:**
- Daniel Monteiro
- Fábio Correia
- Hygor Rasec
- Jeanderson Carvalho

**Professor:** Márcio Garrido  
**Curso:** Engenharia de Software Campus Maricá - 8º Período
**Disciplinas:** Complexidade de Algoritmos; Engenharia de Software Contínua e Experimental

Este projeto modela uma rede de transporte entre diferentes pontos (por exemplo, **Centro**, **Itaipuaçu**, **Ponta Negra**, **Cova da Onça** e **Ubatiba**) usando grafos direcionados.  
Com o grafo, o código calcula rotas mais curtas, simula falhas em estradas e avalia a robustez da rede.

Os principais arquivos são:
- `main.py`: fluxo principal de execução, cálculo da rota mais curta, simulação de falha e análise de impacto.
- `grafo.py`: criação do grafo, definição de custos aleatórios e visualização da rede com destaque para rotas.
- `config.py`: parâmetros de configuração (origem, destino, posições dos nós e rotas).
- `analise.py`: funções auxiliares de análise de caminhos e robustez.
- `simulacao.py`: simulação de falhas aleatórias em estradas da rede.
- `utils.py`: função de visualização de grafos em uma forma mais genérica.

---

## 1. Pré‑requisitos

- **Python 3.8+** instalado (recomendado)
- Acesso ao terminal/PowerShell

---

## 2. Criando o ambiente virtual

É recomendado usar um ambiente virtual para isolar as dependências do projeto.

No **Windows (PowerShell)**, dentro da pasta do projeto, execute:

```powershell
python -m venv venv

# Ativar o ambiente virtual
./venv/Scripts/Activate.ps1
```

No **Linux/macOS** (caso utilize em outro ambiente), dentro da pasta do projeto:

```bash
python3 -m venv venv
source .venv/bin/activate
```

Se a ativação funcionar, o nome do ambiente (geralmente `.venv`) aparecerá no início da linha do terminal.

---

## 3. Dependências (bibliotecas necessárias)

Analisando os arquivos do projeto, são usadas as seguintes bibliotecas externas:

- `networkx` – para criar e manipular grafos, calcular caminhos mínimos, etc.
- `matplotlib` – para gerar gráficos e visualizar o grafo da rede.

```text
pip install networkx matplotlib
```

Existem também módulos da biblioteca padrão do Python (como `random`, `copy`, etc.), que não precisam ser instalados.

---

## 4. Criando o arquivo `requirements.txt`

Depois de ativar o ambiente virtual, crie um arquivo chamado `requirements.txt` na raiz do projeto com o seguinte conteúdo:

```text
pip freeze > requirements.txt
```

---

## 5. Instalando as bibliotecas do projeto

Com o ambiente virtual **ativado** e o arquivo `requirements.txt` criado, instale as dependências:

```bash
pip install -r requirements.txt
```

Isso instalará `networkx` e `matplotlib` na versão mais recente disponível.

Se quiser conferir o que foi instalado:

```bash
pip list
```

---

## 6. Executando o projeto

Com o ambiente virtual ativado e as bibliotecas instaladas:

```bash
python main.py
```

O programa irá:
- Criar a rede de transporte com custos aleatórios nas rotas.
- Exibir a rede original em uma janela gráfica.
- Calcular a rota mais curta entre a origem (`ORIGEM`) e o destino (`DESTINO`) definidos em `config.py`.
- Simular uma falha em uma estrada do caminho encontrado.
- Calcular uma rota alternativa, se existir, e exibir o impacto dessa falha.

---

## 7. Ajustando configurações

Você pode personalizar o comportamento do modelo editando:

- `config.py`:
  - `ORIGEM` e `DESTINO`: mudam o ponto de partida e chegada da rota.
  - `POSICOES_FIXAS`: ajusta a posição dos nós no gráfico.
  - `ROTAS_SEM_CUSTO`: altera as conexões existentes na rede.
- `grafo.py`:
  - Faixa de custos gerados (atualmente entre 10 e 50).
  - Estilo do gráfico e cores.

Depois de qualquer alteração, basta executar novamente:

```bash
python main.py
```

---

## 8. Dicas adicionais

- Se você tiver problemas de permissão ao ativar o ambiente virtual no PowerShell, pode ser necessário ajustar a política de execução:

```powershell
Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned
```

Execute o comando como administrador, se necessário, e depois tente ativar o ambiente novamente.

- Para desativar o ambiente virtual:

```bash
deactivate
```
