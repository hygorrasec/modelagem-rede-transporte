# --- Configurações de Posições e Rótulos ---
UNIDADE_CUSTO = "km" 
ORIGEM = "Centro"
DESTINO = "Ubatiba"

# Posições fixas para manter a consistência visual em todos os gráficos
POSICOES_FIXAS = {
    "Centro": (0, 0),
    "Itaipuaçu": (1, 1),
    "Ponta Negra": (1, -1),
    "Cova da Onça": (2, 1),
    "Ubatiba": (3, 0)
}

# Definição das rotas (arestas) sem custos para a criação do grafo
ROTAS_SEM_CUSTO = [
    ("Centro", "Itaipuaçu"),
    ("Centro", "Ponta Negra"),
    ("Itaipuaçu", "Cova da Onça"),
    ("Ponta Negra", "Ubatiba"),
    ("Cova da Onça", "Ubatiba"),
    ("Itaipuaçu", "Ponta Negra"),
    ("Ponta Negra", "Cova da Onça")
]
