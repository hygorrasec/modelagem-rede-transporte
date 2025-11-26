"""
Utilitarios genericos de visualizacao para uso rapido em experimentos.
"""

import matplotlib.pyplot as plt
import networkx as nx


def mostrar_grafo(grafo: nx.DiGraph, caminho=None, titulo: str = "Rede de Transporte") -> None:
    """
    Exibe um grafo em uma janela separada (fora do Tkinter).

    Util para testes rapidos em notebooks ou scripts; a interface oficial usa
    a versao embutida no Tkinter disponivel em `grafo.mostrar_grafo`.
    """
    posicoes = nx.spring_layout(grafo, seed=42)
    plt.figure(figsize=(10, 7))

    cores = ["gold" if no == "Armazem" else "skyblue" for no in grafo.nodes()]
    nx.draw(grafo, posicoes, with_labels=True, node_color=cores, node_size=2200, arrows=True)

    labels = nx.get_edge_attributes(grafo, "weight")
    nx.draw_networkx_edge_labels(grafo, posicoes, edge_labels=labels, font_color="red")

    if caminho:
        arestas = list(zip(caminho[:-1], caminho[1:]))
        nx.draw_networkx_edges(grafo, posicoes, edgelist=arestas, edge_color="green", width=3)

    plt.title(titulo)
    plt.show()
