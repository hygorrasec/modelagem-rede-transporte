"""
Regras de negocio e utilitarios para trabalhar com a rede de transporte.

Toda a logica relacionada ao grafo fica concentrada aqui, separando a
representacao (NetworkX) da camada de interface. Nao ha prints; quem usa
decide como exibir as informacoes.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, Iterable, List, Optional, Sequence, Tuple

import matplotlib.pyplot as plt
import networkx as nx
import random

from config import CUSTO_MAXIMO, CUSTO_MINIMO, POSICOES_FIXAS, ROTAS_SEM_CUSTO

Node = str
Edge = Tuple[Node, Node]


@dataclass
class Caminho:
    """Representa um caminho calculado no grafo."""

    rota: Optional[List[Node]]
    custo_total: Optional[float]

    @property
    def existe(self) -> bool:
        return bool(self.rota)


class RedeTransporte:
    """
    Modelo da rede de transporte.

    Controla a criacao do grafo, remocao de arestas e calculo de rotas,
    mantendo o estado original e o estado atual para permitir reset.
    """

    def __init__(
        self,
        posicoes: Dict[Node, Tuple[float, float]] | None = None,
        rotas: Iterable[Edge] | None = None,
        custo_minimo: int = CUSTO_MINIMO,
        custo_maximo: int = CUSTO_MAXIMO,
    ) -> None:
        self.posicoes = posicoes or POSICOES_FIXAS
        self.rotas = list(rotas or ROTAS_SEM_CUSTO)
        self.custo_minimo = custo_minimo
        self.custo_maximo = custo_maximo

        self.grafo_original: nx.DiGraph | None = None
        self.grafo_atual: nx.DiGraph | None = None
        self.arestas_removidas: List[Edge] = []

    def criar(self) -> nx.DiGraph:
        """Gera um novo grafo direcionado com pesos aleatorios nas arestas."""
        grafo = nx.DiGraph()
        for origem, destino in self.rotas:
            custo = self._gerar_custo()
            grafo.add_edge(origem, destino, weight=custo)

        self.grafo_original = grafo
        self.grafo_atual = grafo.copy()
        self.arestas_removidas.clear()
        return grafo

    def resetar(self) -> Optional[nx.DiGraph]:
        """Restaura o grafo para o estado inicial."""
        if self.grafo_original is None:
            return None
        self.grafo_atual = self.grafo_original.copy()
        self.arestas_removidas.clear()
        return self.grafo_atual

    def caminho_mais_curto(self, origem: Node, destino: Node) -> Caminho:
        """Calcula o caminho minimo entre origem e destino, se existir."""
        if self.grafo_atual is None:
            return Caminho(None, None)

        try:
            rota = nx.dijkstra_path(self.grafo_atual, origem, destino, weight="weight")
            custo = nx.dijkstra_path_length(self.grafo_atual, origem, destino, weight="weight")
            return Caminho(rota, custo)
        except nx.NetworkXNoPath:
            return Caminho(None, None)

    def remover_aresta(self, aresta: Edge) -> bool:
        """
        Remove uma aresta do grafo atual, registrando o historico.

        Retorna True se a remocao aconteceu, False caso contrario.
        """
        if self.grafo_atual is None or not self.grafo_atual.has_edge(*aresta):
            return False
        self.grafo_atual.remove_edge(*aresta)
        self.arestas_removidas.append(aresta)
        return True

    def arestas_com_status(self) -> List[Tuple[str, str, float, str]]:
        """Lista arestas com peso e status (ativa/removida)."""
        ativos = {
            (origem, destino): dados["weight"]
            for origem, destino, dados in (self.grafo_atual.edges(data=True) if self.grafo_atual else [])
        }

        removidas_set = set(self.arestas_removidas)
        linhas: List[Tuple[str, str, float, str]] = []

        for (origem, destino), peso in ativos.items():
            linhas.append((origem, destino, float(peso), "Ativa"))

        for origem, destino in removidas_set:
            if (origem, destino) not in ativos:
                linhas.append((origem, destino, float("nan"), "Removida"))
        return linhas

    def simular_falha_no_caminho(self, caminho: Sequence[Node]) -> Optional[Edge]:
        """
        Remove uma aresta aleatoria do caminho informado.

        Retorna a aresta removida ou None caso o caminho seja invalido.
        """
        if self.grafo_atual is None or not caminho or len(caminho) < 2:
            return None

        arestas = [(caminho[i], caminho[i + 1]) for i in range(len(caminho) - 1)]
        for origem, destino in arestas:
            if not self.grafo_atual.has_edge(origem, destino):
                return None

        aresta_escolhida = random.choice(arestas)
        self.remover_aresta(aresta_escolhida)
        return aresta_escolhida

    def _gerar_custo(self) -> int:
        """Gera custo inteiro dentro da faixa configurada."""
        return random.randint(self.custo_minimo, self.custo_maximo)


def formatar_label(nome: str) -> str:
    """Quebra nomes longos em duas linhas para melhor leitura no grafico."""
    partes = nome.split()
    if len(partes) > 1:
        meio = len(partes) // 2
        return " ".join(partes[:meio]) + "\n" + " ".join(partes[meio:])
    return nome


def mostrar_grafo(
    fig: plt.Figure,
    grafo: nx.DiGraph,
    posicoes: Dict[Node, Tuple[float, float]],
    caminho: Optional[Sequence[Node]] = None,
    titulo: str = "Rede de Transporte",
) -> None:
    """
    Desenha o grafo dentro de uma figura do matplotlib ja embutida no Tkinter.

    O grafico e sempre limpado antes de desenhar, mantendo o canvas consistente.
    """
    fig.clear()
    eixo = fig.add_subplot(111)
    eixo.set_facecolor("#0f1115")

    cores = []
    for no in grafo.nodes():
        if caminho and no in caminho:
            if no == caminho[0]:
                cores.append("#f6c344")
            elif no == caminho[-1]:
                cores.append("#46c28e")
            else:
                cores.append("#f45b69")
        else:
            cores.append("#48a8ff")

    labels_formatados = {n: formatar_label(n) for n in grafo.nodes()}
    nx.draw_networkx_nodes(
        grafo,
        posicoes,
        node_color=cores,
        node_size=4400,
        ax=eixo,
        edgecolors="white",
        linewidths=2,
    )
    nx.draw_networkx_labels(grafo, posicoes, labels=labels_formatados, font_weight="bold", ax=eixo, font_size=9)

    nx.draw_networkx_edges(grafo, posicoes, arrowstyle="->", arrowsize=16, edge_color="#888", width=2, ax=eixo)

    labels = nx.get_edge_attributes(grafo, "weight")
    nx.draw_networkx_edge_labels(grafo, posicoes, edge_labels=labels, font_color="#f45b69", ax=eixo, font_size=8)

    if caminho:
        edges_caminho = list(zip(caminho[:-1], caminho[1:]))
        nx.draw_networkx_edges(
            grafo,
            posicoes,
            edgelist=edges_caminho,
            width=4,
            edge_color="#46c28e",
            ax=eixo,
            arrowstyle="->",
            arrowsize=20,
        )

    eixo.set_title(titulo, color="white", fontsize=12, pad=16)
    eixo.axis("off")

    if caminho:
        eixo.text(
            0.02,
            0.98,
            "- Origem: amarelo\n- Destino: verde\n- Caminho: vermelho",
            transform=eixo.transAxes,
            color="white",
            fontsize=9,
            verticalalignment="top",
            bbox=dict(boxstyle="round,pad=0.4", facecolor="#111", alpha=0.85),
        )
