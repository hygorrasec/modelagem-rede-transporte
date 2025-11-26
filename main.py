"""
Aplicacao Tkinter para simular a rede de transporte com experiencia visual.

A interface concentra todas as interacoes: calculo de rota, remocao de
arestas via clique no grafo, exibicao de tabelas e exportacao dos dados.
"""

from __future__ import annotations

from pathlib import Path
from typing import Optional, Sequence

import tkinter as tk
from tkinter import filedialog, messagebox, ttk

import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

from config import POSICOES_FIXAS, UNIDADE_CUSTO
from exportacao import salvar_relatorio
from grafo import Caminho, RedeTransporte, mostrar_grafo


class Aplicacao:
    """Controlador principal da interface e da orquestracao do modelo."""

    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Simulador de Rede de Transporte")
        self.root.geometry("1200x720")
        self.root.configure(bg="#0c0e12")

        self.rede = RedeTransporte()
        self.caminho_atual: Caminho = Caminho(None, None)
        self.origem_selecionada: Optional[str] = None
        self.destino_selecionado: Optional[str] = None

        self.status_var = tk.StringVar(value="Clique em 'Gerar rede' para iniciar.")
        self.modo_remocao = False

        self._configurar_estilos()
        self._construir_layout()

    def _configurar_estilos(self) -> None:
        """Aplica um tema escuro e consistente aos componentes."""
        estilo = ttk.Style()
        estilo.theme_use("clam")
        estilo.configure(
            "TFrame",
            background="#0c0e12",
        )
        estilo.configure(
            "TLabel",
            background="#0c0e12",
            foreground="#e5e5e5",
            font=("Segoe UI", 10),
        )
        estilo.configure(
            "Titulo.TLabel",
            font=("Segoe UI Semibold", 12),
            foreground="#86c7ff",
        )
        estilo.configure(
            "Status.TLabel",
            background="#12151d",
            foreground="#cdd9ed",
            padding=6,
        )
        estilo.configure(
            "TButton",
            background="#1a73e8",
            foreground="white",
            padding=8,
            font=("Segoe UI Semibold", 10),
        )
        estilo.map(
            "TButton",
            background=[("active", "#4d8df0"), ("pressed", "#1a5bbd")],
        )
        estilo.configure(
            "Danger.TButton",
            background="#d9534f",
            foreground="white",
        )
        estilo.map(
            "Danger.TButton",
            background=[("active", "#e67370"), ("pressed", "#b33b36")],
        )
        estilo.configure(
            "Secondary.TButton",
            background="#3b3f4a",
            foreground="white",
        )
        estilo.configure(
            "Treeview",
            background="#11141c",
            fieldbackground="#11141c",
            foreground="#e5e5e5",
            rowheight=28,
            bordercolor="#1f2530",
            borderwidth=0,
        )
        estilo.configure(
            "Treeview.Heading",
            background="#161b25",
            foreground="#cdd9ed",
            relief="flat",
            font=("Segoe UI Semibold", 10),
        )
        estilo.map(
            "Treeview",
            background=[("selected", "#1a73e8")],
            foreground=[("selected", "white")],
        )

    def _construir_layout(self) -> None:
        """Monta a estrutura de frames, botoes, tabelas e grafico."""
        topo = ttk.Frame(self.root, padding=(16, 12))
        topo.pack(fill="x")

        ttk.Label(topo, text="Origem:").grid(row=0, column=0, sticky="w")
        self.combo_origem = ttk.Combobox(topo, values=list(POSICOES_FIXAS.keys()), width=18)
        self.combo_origem.grid(row=0, column=1, padx=(6, 18))

        ttk.Label(topo, text="Destino:").grid(row=0, column=2, sticky="w")
        self.combo_destino = ttk.Combobox(topo, values=list(POSICOES_FIXAS.keys()), width=18)
        self.combo_destino.grid(row=0, column=3, padx=(6, 18))

        ttk.Button(topo, text="Gerar rede", command=self.gerar_rede, style="Secondary.TButton").grid(
            row=0, column=4, padx=4
        )
        ttk.Button(topo, text="Calcular rota", command=self.calcular_rota).grid(
            row=0, column=5, padx=4
        )
        ttk.Button(topo, text="Resetar", command=self.resetar_rede, style="Danger.TButton").grid(
            row=0, column=6, padx=4
        )
        ttk.Button(topo, text="Exportar dados", command=self.exportar_dados, style="Secondary.TButton").grid(
            row=0, column=7, padx=4
        )

        topo.grid_columnconfigure(8, weight=1)

        status = ttk.Label(self.root, textvariable=self.status_var, style="Status.TLabel")
        status.pack(fill="x", padx=0, pady=(0, 6))

        corpo = ttk.Frame(self.root, padding=(12, 0))
        corpo.pack(fill="both", expand=True)

        esquerda = ttk.Frame(corpo)
        esquerda.pack(side="left", fill="both", expand=True)

        self.figura = plt.Figure(figsize=(6.5, 5.5), facecolor="#0f1115")
        self.canvas = FigureCanvasTkAgg(self.figura, master=esquerda)
        self.canvas.get_tk_widget().pack(fill="both", expand=True)
        self.canvas.mpl_connect("button_press_event", self._on_click_grafo)

        direita = ttk.Frame(corpo, width=380, padding=(12, 0))
        direita.pack(side="right", fill="y")

        bloco_info = ttk.Frame(direita)
        bloco_info.pack(fill="x", pady=(0, 12))
        ttk.Label(bloco_info, text="Informacoes da rota", style="Titulo.TLabel").pack(anchor="w")
        self.texto_rota = tk.Text(bloco_info, height=6, bg="#0f1115", fg="#e5e5e5", relief="flat", padx=10, pady=8)
        self.texto_rota.configure(state="disabled")
        self.texto_rota.pack(fill="x", pady=(6, 0))

        bloco_tabela = ttk.Frame(direita)
        bloco_tabela.pack(fill="both", expand=True)
        ttk.Label(bloco_tabela, text="Arestas e custos", style="Titulo.TLabel").pack(anchor="w")

        colunas = ("origem", "destino", "custo", "status")
        self.tabela = ttk.Treeview(bloco_tabela, columns=colunas, show="headings", selectmode="browse")
        self.tabela.heading("origem", text="Origem")
        self.tabela.heading("destino", text="Destino")
        self.tabela.heading("custo", text=f"Custo ({UNIDADE_CUSTO})")
        self.tabela.heading("status", text="Status")
        self.tabela.column("origem", width=90, anchor="w")
        self.tabela.column("destino", width=110, anchor="w")
        self.tabela.column("custo", width=90, anchor="center")
        self.tabela.column("status", width=90, anchor="center")
        self.tabela.pack(fill="both", expand=True, pady=(6, 0))

        info_clique = ttk.Label(
            direita,
            text="Dica: apos calcular uma rota, clique em uma aresta no grafo para remove-la e ver o impacto.",
            wraplength=320,
            foreground="#9bb4d0",
        )
        info_clique.pack(fill="x", pady=(8, 10))

    def gerar_rede(self) -> None:
        """Cria um novo grafo e atualiza todas as visoes."""
        grafo = self.rede.criar()
        self.caminho_atual = Caminho(None, None)
        self.modo_remocao = False
        self._desenhar_grafo(grafo, caminho=None, titulo="Rede de transporte - completa")
        self._atualizar_tabela()
        self._escrever_rota("Rede gerada com custos aleatorios.\nSelecione origem e destino para calcular.")
        self._status("Rede criada. Selecione origem e destino e clique em 'Calcular rota'.")

    def calcular_rota(self) -> None:
        """Calcula o caminho minimo entre os nos escolhidos e destaca no grafo."""
        if self.rede.grafo_atual is None:
            self._status("Gere a rede antes de calcular a rota.")
            messagebox.showwarning("Rede nao criada", "Clique em 'Gerar rede' antes de calcular a rota.")
            return

        self.origem_selecionada = self.combo_origem.get()
        self.destino_selecionado = self.combo_destino.get()

        if not self.origem_selecionada or not self.destino_selecionado:
            self._status("Escolha origem e destino para continuar.")
            messagebox.showerror("Dados invalidos", "Origem e destino sao obrigatorios.")
            return
        if self.origem_selecionada == self.destino_selecionado:
            self._status("Origem e destino devem ser diferentes.")
            messagebox.showerror("Dados invalidos", "Escolha pontos diferentes para origem e destino.")
            return

        self.caminho_atual = self.rede.caminho_mais_curto(self.origem_selecionada, self.destino_selecionado)
        if not self.caminho_atual.existe:
            self._desenhar_grafo(
                self.rede.grafo_atual,
                caminho=None,
                titulo=f"Sem rota entre {self.origem_selecionada} e {self.destino_selecionado}",
            )
            self._escrever_rota("Nao ha caminho disponivel entre os pontos selecionados.")
            self._status("Nenhum caminho disponivel apos a ultima alteracao.")
            return

        self._desenhar_grafo(
            self.rede.grafo_atual,
            caminho=self.caminho_atual.rota,
            titulo=f"Rota {self.origem_selecionada} -> {self.destino_selecionado} ({self.caminho_atual.custo_total} {UNIDADE_CUSTO})",
        )
        self._escrever_rota(self._formatar_texto_rota(self.caminho_atual.rota, self.caminho_atual.custo_total))
        self._status("Rota calculada. Clique em uma aresta no grafo para remove-la.")
        self.modo_remocao = True

    def resetar_rede(self) -> None:
        """Restabelece o grafo para o estado inicial desta execucao."""
        grafo = self.rede.resetar()
        if grafo is None:
            self._status("Gere a rede antes de tentar resetar.")
            messagebox.showwarning("Rede nao criada", "Clique em 'Gerar rede' primeiro.")
            return

        self.caminho_atual = Caminho(None, None)
        self.modo_remocao = False
        self._desenhar_grafo(grafo, caminho=None, titulo="Rede resetada - estado original")
        self._atualizar_tabela()
        self._escrever_rota("Rede restaurada ao estado original.\nCalcule uma nova rota para continuar.")
        self._status("Rede resetada. Calcule a rota novamente.")

    def exportar_dados(self) -> None:
        """Solicita o caminho de saida e salva um relatorio dos dados exibidos."""
        if self.rede.grafo_atual is None:
            self._status("Crie a rede antes de exportar.")
            messagebox.showwarning("Nada para exportar", "Gere a rede e calcule uma rota antes de exportar.")
            return

        destino = filedialog.asksaveasfilename(
            defaultextension=".csv",
            filetypes=(
                ("Planilha CSV", "*.csv"),
                ("Texto formatado", "*.txt"),
            ),
            title="Salvar dados exibidos",
        )
        if not destino:
            return

        relatorio = self._coletar_relatorio()
        salvar_relatorio(Path(destino), relatorio)
        self._status(f"Dados exportados para {destino}")

    def _on_click_grafo(self, event) -> None:
        """Remove a aresta mais proxima do clique e recalcula a rota automaticamente."""
        if not self.modo_remocao or self.rede.grafo_atual is None:
            return
        if event.xdata is None or event.ydata is None:
            return

        alvo = self._aresta_mais_proxima(event.xdata, event.ydata)
        if not alvo:
            return

        removida = self.rede.remover_aresta(alvo)
        if not removida:
            return

        if self.origem_selecionada and self.destino_selecionado:
            self.caminho_atual = self.rede.caminho_mais_curto(self.origem_selecionada, self.destino_selecionado)
        else:
            self.caminho_atual = Caminho(None, None)

        self._atualizar_tabela()

        if self.caminho_atual.existe:
            self._desenhar_grafo(
                self.rede.grafo_atual,
                caminho=self.caminho_atual.rota,
                titulo=f"Rota atualizada ({self.caminho_atual.custo_total} {UNIDADE_CUSTO})",
            )
            self._escrever_rota(
                "Aresta removida: "
                f"{alvo[0]} -> {alvo[1]}\n\n"
                + self._formatar_texto_rota(self.caminho_atual.rota, self.caminho_atual.custo_total)
            )
            self._status("Rota recalculada apos remover a aresta selecionada.")
        else:
            self._desenhar_grafo(
                self.rede.grafo_atual,
                caminho=None,
                titulo=f"Sem caminho entre {self.origem_selecionada} e {self.destino_selecionado}",
            )
            self._escrever_rota(
                f"Aresta removida: {alvo[0]} -> {alvo[1]}\n\n"
                "Nao ha rota alternativa entre os pontos selecionados."
            )
            self._status("Sem rota alternativa apos a remocao da aresta.")

    def _aresta_mais_proxima(self, x_click: float, y_click: float) -> Optional[tuple[str, str]]:
        """Encontra a aresta cujo ponto medio esta mais proximo do clique."""
        if self.rede.grafo_atual is None:
            return None

        mais_proxima: Optional[tuple[str, str]] = None
        menor_dist = float("inf")
        for origem, destino in self.rede.grafo_atual.edges():
            x1, y1 = POSICOES_FIXAS[origem]
            x2, y2 = POSICOES_FIXAS[destino]
            mx, my = (x1 + x2) / 2, (y1 + y2) / 2
            dist = ((x_click - mx) ** 2 + (y_click - my) ** 2) ** 0.5
            if dist < menor_dist and dist < 0.3:
                menor_dist = dist
                mais_proxima = (origem, destino)
        return mais_proxima

    def _atualizar_tabela(self) -> None:
        """Atualiza a Treeview com arestas ativas e removidas."""
        self.tabela.delete(*self.tabela.get_children())
        for origem, destino, custo, status in self.rede.arestas_com_status():
            custo_str = "-" if status == "Removida" else f"{custo:.0f}"
            self.tabela.insert("", "end", values=(origem, destino, custo_str, status))

    def _desenhar_grafo(self, grafo, caminho: Optional[Sequence[str]], titulo: str) -> None:
        """Redesenha o canvas matplotlib e forca refresh."""
        mostrar_grafo(self.figura, grafo, POSICOES_FIXAS, caminho, titulo)
        self.canvas.draw()

    def _escrever_rota(self, conteudo: str) -> None:
        """Atualiza o bloco de texto de rota com mensagem formatada."""
        self.texto_rota.configure(state="normal")
        self.texto_rota.delete("1.0", tk.END)
        self.texto_rota.insert("1.0", conteudo)
        self.texto_rota.configure(state="disabled")

    def _status(self, mensagem: str) -> None:
        """Atualiza a barra de status inferior."""
        self.status_var.set(mensagem)

    def _formatar_texto_rota(self, rota: Sequence[str], custo: float) -> str:
        """Gera texto amigavel para o painel lateral."""
        passos = " -> ".join(rota)
        return f"Rota atual:\n{passos}\n\nCusto total: {custo} {UNIDADE_CUSTO}"

    def _coletar_relatorio(self) -> dict:
        """Agrupa as informacoes exibidas para exportacao."""
        return {
            "titulo": "Simulador de Rede de Transporte",
            "origem": self.origem_selecionada,
            "destino": self.destino_selecionado,
            "caminho": self.caminho_atual.rota,
            "custo": self.caminho_atual.custo_total,
            "unidade": UNIDADE_CUSTO,
            "arestas": self.rede.arestas_com_status(),
            "arestas_removidas": list(self.rede.arestas_removidas),
        }


if __name__ == "__main__":
    tk_root = tk.Tk()
    app = Aplicacao(tk_root)
    tk_root.mainloop()
