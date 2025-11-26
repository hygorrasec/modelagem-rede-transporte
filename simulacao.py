"""
Simulacoes auxiliares usadas pela interface ou em testes de robustez.

Todas as funcoes retornam dados em vez de imprimir, permitindo que a camada
de apresentacao decida como exibir o resultado.
"""

from __future__ import annotations

import random
from typing import Dict, Optional

import networkx as nx


def simular_falha_aleatoria(
    grafo: nx.DiGraph, origem: str, destino: str
) -> Dict[str, Optional[object]]:
    """
    Remove uma aresta aleatoria e tenta recalcular a rota.

    Retorna um dicionario com:
    - falha: aresta removida
    - caminho_alternativo: lista de nos ou None
    - custo: custo do caminho alternativo ou None
    - grafo_resultante: grafo apos a remocao
    """
    if not grafo.edges:
        return {"falha": None, "caminho_alternativo": None, "custo": None, "grafo_resultante": grafo}

    falha = random.choice(list(grafo.edges()))
    grafo_temp = grafo.copy()
    grafo_temp.remove_edge(*falha)

    try:
        caminho_alt = nx.shortest_path(grafo_temp, origem, destino, weight="weight")
        custo_alt = nx.shortest_path_length(grafo_temp, origem, destino, weight="weight")
    except nx.NetworkXNoPath:
        caminho_alt, custo_alt = None, None

    return {
        "falha": falha,
        "caminho_alternativo": caminho_alt,
        "custo": custo_alt,
        "grafo_resultante": grafo_temp,
    }
