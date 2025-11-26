"""
Funcoes auxiliares de analise da rede.

Mantidas sem efeitos colaterais (sem prints) para uso direto na interface.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Tuple

import networkx as nx


def caminho_mais_curto(grafo: nx.DiGraph, origem: str, destino: str) -> Tuple[Optional[list], Optional[float]]:
    """Retorna o caminho minimo e o custo, ou (None, None) se nao existir."""
    try:
        caminho = nx.shortest_path(grafo, origem, destino, weight="weight")
        custo = nx.shortest_path_length(grafo, origem, destino, weight="weight")
        return caminho, custo
    except nx.NetworkXNoPath:
        return None, None


def analisar_robustez(grafo: nx.DiGraph) -> List[Dict[str, str]]:
    """
    Avalia o impacto de remover cada aresta, retornando o status de conectividade.

    Retorna uma lista de dicionarios com os campos:
    - aresta: tupla (origem, destino)
    - conectado: bool indicando se o grafo permanece fortemente conectado
    - status: descricao curta
    """
    resultados: List[Dict[str, str]] = []
    for aresta in grafo.edges():
        copia = grafo.copy()
        copia.remove_edge(*aresta)
        conectado = nx.is_strongly_connected(copia)
        resultados.append(
            {
                "aresta": aresta,
                "conectado": conectado,
                "status": "Rede ainda conectada" if conectado else "Rede desconectada",
            }
        )
    return resultados
