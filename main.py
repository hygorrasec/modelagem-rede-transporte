from config import ORIGEM, DESTINO, POSICOES_FIXAS
from grafo import criar_grafo, mostrar_grafo, caminho_mais_curto, simular_falha_no_caminho

def linha(titulo=""):
    barra = "═" * 54
    if titulo:
        return f"{barra}\n{titulo.center(54)}\n{barra}"
    return barra

def formatar_custos(G):
    custos = []
    for u, v, data in G.edges(data=True):
        custo = data.get("weight", "?")
        custos.append(f"{u} → {v}")
    return custos

def formatar_lista_custos(G):
    linhas = []
    for u, v, data in G.edges(data=True):
        custo = data.get("weight", "?")
        texto = f"{u} → {v}"
        pontos = "." * (35 - len(texto))
        linhas.append(f"{texto} {pontos} {custo} km")
    return "\n".join(linhas)

def executar_analise():
    """Sequência principal de execução do cálculo de rotas e simulação de falha."""

    # 1 - Criar grafo
    G_original = criar_grafo()

    # EXIBIR CUSTOS NO MODELO NOVO
    print("\n" + linha("PARTE 1: REDE ORIGINAL"))
    print(formatar_lista_custos(G_original))
    print()

    mostrar_grafo(G_original, POSICOES_FIXAS, titulo="Rede de Transporte Inicial (Todas as Rotas)")

    # 3 - Parte 2: Rota inicial
    print("\n" + linha("PARTE 2: CÁLCULO DA ROTA 1 (Centro → Ubatiba)"))
    caminho_inicial, custo_inicial = caminho_mais_curto(G_original, ORIGEM, DESTINO)

    if caminho_inicial:
        mostrar_grafo(G_original, POSICOES_FIXAS, caminho_inicial,
                      titulo="Rota 1: Centro → Ubatiba (Caminho Mais Curto Original)")

        caminho_formatado = " → ".join(caminho_inicial)
        print("Caminho mais curto:")
        print(caminho_formatado)
        print(f"Distância total: {custo_inicial} km\n")

        # 4 - Simular falha
        G_falha, aresta_removida = simular_falha_no_caminho(G_original, caminho_inicial)

        # 5 - Parte 3
        print("\n" + linha("PARTE 3: SIMULAÇÃO DE FALHA E ROTA 2"))

        if G_falha and aresta_removida:
            estrada_removida = f"{aresta_removida[0]} → {aresta_removida[1]}"
            print(f"Falha simulada na estrada: {estrada_removida}\n")

            novo_caminho, novo_custo = caminho_mais_curto(G_falha, ORIGEM, DESTINO)

            if novo_caminho:
                mostrar_grafo(
                    G_falha,
                    POSICOES_FIXAS,
                    novo_caminho,
                    titulo=f"Rota 2: Alternativa após Falha em {estrada_removida}"
                )

                caminho_formatado = " → ".join(novo_caminho)
                print("Novo caminho mais curto:")
                print(caminho_formatado)
                print(f"Distância total: {novo_custo} km\n")

                print("\n" + linha("ANÁLISE DE IMPACTO"))
                print(f"• Distância original (Rota 1): {custo_inicial} km")
                print(f"• Distância alternativa (Rota 2): {novo_custo} km")

                aumento = novo_custo - custo_inicial
                percentual = (aumento / custo_inicial) * 100
                print(f"• Acréscimo devido à falha: {aumento} km ({percentual:.1f}%)\n")

                # ===== CLASSIFICAÇÃO DA ROBUSTEZ =====
                if aumento == 0:
                    robustez = "ALTA - Nenhum impacto percebido"
                elif percentual <= 10:
                    robustez = "ALTA - O impacto foi pequeno"
                elif percentual <= 30:
                    robustez = "MÉDIA - A rede sofreu impacto moderado"
                else:
                    robustez = "BAIXA - Alto impacto na performance da rede"
                # =====================================

                print("ROBUSTEZ DA REDE:")
                print(f"✔ {robustez}")
                print(linha())


if __name__ == "__main__":
    executar_analise()
