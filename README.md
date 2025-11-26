# Simulador de Rede de Transporte (GUI)

Aplicacao grafica em Tkinter para modelar uma rede de transporte, calcular rotas minimas, remover arestas interativamente e exportar o que esta sendo exibido para CSV ou TXT. A UI substitui qualquer saida no terminal e concentra toda a experiencia em uma janela unica.

## Visao geral

- Criacao de grafos direcionados com pesos aleatorios configuraveis.
- Selecionar origem/destino, calcular o caminho minimo (Dijkstra) e destacar visualmente o trajeto.
- Remover arestas clicando no grafo, com recalculo automatico do melhor caminho.
- Painel lateral com resumo da rota e tabela de arestas (ativas e removidas).
- Exportacao dos dados visiveis (rota, custos, arestas, historico de remocao) para CSV ou TXT formatado.

## Requisitos

- Python 3.8 ou superior.
- Bibliotecas: `networkx`, `matplotlib`, `tkinter` (vem com CPython). Listei tudo em `requirements.txt`.

## Instalacao rapida

```bash
python -m venv venv
./venv/Scripts/Activate.ps1    # Windows/PowerShell
# ou source venv/bin/activate  # Linux/macOS
pip install -r requirements.txt
```

## Como executar

```bash
python main.py
```

A janela abre com um canvas de grafo a esquerda e controles/tabelas a direita.

1) Clique em **Gerar rede** para criar um novo grafo com custos aleatorios.  
2) Escolha **Origem** e **Destino** e clique em **Calcular rota**.  
3) Clique em qualquer aresta do grafo para remove-la e ver o impacto; o caminho minimo e recalculado automaticamente.  
4) Use **Exportar dados** para salvar o que esta na tela (CSV ou TXT com cabecalhos e separacoes).  
5) Use **Resetar** para voltar ao estado original desta execucao.

## Exportacao

- CSV: inclui cabecalho, resumo da rota e tabela de arestas (origem, destino, custo, status). Separador `;`.
- TXT: inclui titulo, data/hora, resumo de rota, tabela alinhada de arestas e historico de remocoes.
- A escolha do formato e feita pela extensao do arquivo digitada no dialogo de salvar.

## Manutencao e pontos de extensao

- `config.py`: posicoes fixas dos nos (`POSICOES_FIXAS`), rotas iniciais (`ROTAS_SEM_CUSTO`), faixa de custos (`CUSTO_MINIMO`/`CUSTO_MAXIMO`) e unidade (`UNIDADE_CUSTO`).  
- `grafo.py`: regra de negocio (`RedeTransporte`), calculo de caminho minimo (`Caminho`) e desenho do grafo embutido (`mostrar_grafo`).  
- `main.py`: interface Tkinter, orquestracao de eventos, atualizacao de tabelas, barra de status e exportacao.  
- `exportacao.py`: escrita em CSV/TXT com cabecalhos, separacoes e padronizacao visual.  
- `analise.py` / `simulacao.py` / `utils.py`: utilitarios de apoio para analises e experimentos, sem efeitos colaterais no terminal.

### Estilo e UX

- Tema escuro consistente, tipografia Segoe UI, Treeview customizada, instrucoes inline.
- Todas as mensagens sao exibidas na propria janela; nao ha logs no terminal.
- O canvas do matplotlib e embutido na UI, evitando janelas soltas.

## Como o codigo esta organizado

- Logica separada de interface: a UI consome o modelo `RedeTransporte` e decide como exibir.  
- Sem `print`: qualquer feedback vai para a barra de status ou widgets.  
- Docstrings e comentarios pontuais explicam a intencao de cada funcao e bloco relevante.

## Dicas para evolucao

- Adicionar cenarios de simulacao automatica reutilizando `simulacao.simular_falha_aleatoria`.
- Salvar/abrir topologias (serializar pesos/arestas) em JSON para reuso de redes.
- Trocar o layout de posicoes fixas por um layout automatico quando novos nos forem adicionados.
