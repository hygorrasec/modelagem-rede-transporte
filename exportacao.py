"""
Utilitario de exportacao dos dados exibidos na interface.

Suporta exportar para CSV (para analise em planilhas) e TXT formatado (para
leitura rapida). A escolha e baseada na extensao do arquivo informada pelo
usuario.
"""

from __future__ import annotations

import csv
import datetime as dt
from pathlib import Path
from typing import Tuple


EdgeStatus = Tuple[str, str, float, str]


def salvar_relatorio(destino: Path, relatorio: dict) -> None:
    """
    Seleciona o formato adequado e salva o relatorio em disco.

    Parameters
    ----------
    destino : Path
        Caminho escolhido pelo usuario, incluindo a extensao (.csv ou .txt).
    relatorio : dict
        Estrutura com campos:
            - titulo
            - origem
            - destino
            - caminho (lista de nos ou None)
            - custo (float ou None)
            - unidade (str)
            - arestas (lista de tuplas origem, destino, custo, status)
            - arestas_removidas (lista de tuplas)
    """
    destino.parent.mkdir(parents=True, exist_ok=True)
    if destino.suffix.lower() == ".txt":
        _salvar_txt(destino, relatorio)
    else:
        _salvar_csv(destino, relatorio)


def _salvar_csv(destino: Path, relatorio: dict) -> None:
    """Gera planilha com cabecalho, resumo e tabela de arestas."""
    with destino.open("w", newline="", encoding="utf-8") as arquivo:
        writer = csv.writer(arquivo, delimiter=";")
        writer.writerow([relatorio.get("titulo", "Relatorio de Rede de Transporte")])
        writer.writerow(["Gerado em", dt.datetime.now().isoformat(timespec="seconds")])
        writer.writerow([])

        writer.writerow(["Origem", relatorio.get("origem") or "-"])
        writer.writerow(["Destino", relatorio.get("destino") or "-"])
        writer.writerow(
            [
                "Caminho",
                " -> ".join(relatorio.get("caminho") or ["Nao calculado"]),
            ]
        )
        custo = relatorio.get("custo")
        unidade = relatorio.get("unidade", "")
        writer.writerow(["Custo total", f"{custo} {unidade}" if custo is not None else "-"])
        writer.writerow([])

        writer.writerow(["Arestas (origem;destino;custo;status)"])
        writer.writerow(["Origem", "Destino", f"Custo ({unidade})", "Status"])
        for origem, destino, custo, status in relatorio.get("arestas", []):
            custo_str = "-" if status == "Removida" else f"{custo:.0f}"
            writer.writerow([origem, destino, custo_str, status])


def _salvar_txt(destino: Path, relatorio: dict) -> None:
    """Gera texto formatado com blocos delimitados."""
    linhas = []
    linhas.append(relatorio.get("titulo", "Relatorio de Rede de Transporte"))
    linhas.append("=" * 60)
    linhas.append(f"Gerado em: {dt.datetime.now().isoformat(timespec='seconds')}")
    linhas.append("")

    origem = relatorio.get("origem") or "-"
    destino = relatorio.get("destino") or "-"
    caminho = relatorio.get("caminho") or ["Nao calculado"]
    custo = relatorio.get("custo")
    unidade = relatorio.get("unidade", "")

    linhas.append("Resumo da rota")
    linhas.append("-" * 60)
    linhas.append(f"Origem : {origem}")
    linhas.append(f"Destino: {destino}")
    linhas.append(f"Caminho: {' -> '.join(caminho)}")
    linhas.append(f"Custo  : {custo} {unidade}" if custo is not None else "Custo  : -")
    linhas.append("")

    linhas.append("Arestas e custos")
    linhas.append("-" * 60)
    for origem, destino, custo, status in relatorio.get("arestas", []):
        custo_str = "-" if status == "Removida" else f"{custo:.0f} {unidade}"
        linhas.append(f"{origem:15} -> {destino:15} | {custo_str:10} | {status}")

    removidas = relatorio.get("arestas_removidas") or []
    if removidas:
        linhas.append("")
        linhas.append("Historico de arestas removidas")
        linhas.append("-" * 60)
        for origem, destino in removidas:
            linhas.append(f"- {origem} -> {destino}")

    destino.write_text("\n".join(linhas), encoding="utf-8")
