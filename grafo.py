import networkx as nx
import matplotlib.pyplot as plt
import copy
import random
from config import UNIDADE_CUSTO, ORIGEM, DESTINO, ROTAS_SEM_CUSTO

# ============================================================
# CRIAÇÃO E MODELAGEM DO GRAFO
# ============================================================

def formatar_label(nome):
    # regra simples: quebra no espaço mais próximo do meio
    partes = nome.split()
    if len(partes) > 1:
        meio = len(partes) // 2
        return " ".join(partes[:meio]) + "\n" + " ".join(partes[meio:])
    return nome


def criar_grafo():
    """Cria um grafo direcionado e ponderado com custos randomizados."""
    
    G = nx.DiGraph()
    
    print("--- Custos Gerados Nesta Execução ---")
    for origem, destino in ROTAS_SEM_CUSTO:
        # Custo gerado aleatoriamente e fixado para esta execução (10 a 50)
        custo = random.randint(10, 50) 
        G.add_edge(origem, destino, weight=custo)
        print(f"Custo: {origem} -> {destino} = {custo}")
    
    return G

# ============================================================
# VISUALIZAÇÃO E SIMULAÇÃO
# ============================================================

def mostrar_grafo(G, pos, caminho=None, titulo="Rede de Transporte"):
    """Visualiza o grafo usando NetworkX e Matplotlib."""
    plt.rcParams.update({
    "figure.facecolor": "#212121",   # cor do fundo estilo ChatGPT
    "axes.facecolor": "#212121",     # área do gráfico
    "savefig.facecolor": "#212121",  # pra manter a cor ao salvar
    "text.color": "white",
    "axes.labelcolor": "white",
    "xtick.color": "white",
    "ytick.color": "white"
})
    plt.figure(figsize=(10, 7))
    
    cores = ["#FFC800" if n == ORIGEM else "#00935B" for n in G.nodes()]
    
    nx.draw_networkx_nodes(G, pos, node_color=cores, node_size=4400)
    labels_formatados = {n: formatar_label(n) for n in G.nodes()}
    nx.draw_networkx_labels(G, pos, labels=labels_formatados, font_weight='bold')

    
    # Desenha todas as arestas
    nx.draw_networkx_edges(G, pos, arrowstyle='->', arrowsize=20, edge_color="gray", width=1.5)
    
    # Adicionar labels de peso (custos)
    labels = nx.get_edge_attributes(G, 'weight')
    nx.draw_networkx_edge_labels(G, pos, edge_labels=labels, font_color="red")
    
    # Destacar o caminho (Rota 1 ou Rota 2)
    if caminho:
        edges = list(zip(caminho[:-1], caminho[1:]))
        nx.draw_networkx_edges(G, pos, edgelist=edges, edge_color="green", width=3)
    
    plt.title(
    titulo,
    fontsize=18,
    color="#E5E7EB",      # cinza claro do ChatGPT
    fontweight="bold",
    pad=20                # espaço entre o título e o gráfico
)
    plt.axis('off')
    plt.show()

def caminho_mais_curto(G, origem, destino):
    """Calcula o caminho e o custo mínimo usando o algoritmo de Dijkstra."""
    try:
        caminho = nx.dijkstra_path(G, origem, destino, weight='weight')
        custo = nx.dijkstra_path_length(G, origem, destino, weight='weight')
        return caminho, custo
    except nx.NetworkXNoPath:
        print(f"AVISO: Nenhum caminho disponível de {origem} até {destino}.")
        return None, None

def simular_falha_no_caminho(G_original, caminho_a_falhar):
    """Cria uma cópia do grafo e remove ALEATORIAMENTE uma estrada do caminho informado."""
    if not caminho_a_falhar or len(caminho_a_falhar) < 2:
        return None, None

    G_falha = copy.deepcopy(G_original)

    # Lista TODAS as arestas do caminho
    arestas_possiveis = [
        (caminho_a_falhar[i], caminho_a_falhar[i+1])
        for i in range(len(caminho_a_falhar) - 1)
    ]

    # Escolhe UMA aresta aleatória
    aresta_removida = random.choice(arestas_possiveis)

    origem_falha, destino_falha = aresta_removida

    # Remove a aresta sorteada
    if G_falha.has_edge(origem_falha, destino_falha):
        G_falha.remove_edge(origem_falha, destino_falha)

    return G_falha, aresta_removida