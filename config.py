"""
Configuracoes centrais usadas pela aplicacao.

Os valores aqui definidos sao carregados tanto pelo modelo de grafo quanto
pela interface. Mante-los em um unico lugar facilita manutencao e testes.
"""

# Unidade de custo exibida na interface e nos relatorios exportados.
UNIDADE_CUSTO = "km"

# Posicoes fixas para manter a consistencia visual em todos os graficos.
POSICOES_FIXAS = {
    "Centro": (0, 0),
    "Itaipuacu": (1, 1),
    "Ponta Negra": (1, -1),
    "Cova da Onca": (2, 1),
    "Ubatiba": (3, 0),
}

# Definicao das rotas (arestas) direcionais iniciais.
ROTAS_SEM_CUSTO = [
    ("Centro", "Itaipuacu"),
    ("Itaipuacu", "Centro"),
    ("Centro", "Ponta Negra"),
    ("Ponta Negra", "Centro"),
    ("Itaipuacu", "Cova da Onca"),
    ("Cova da Onca", "Itaipuacu"),
    ("Ponta Negra", "Ubatiba"),
    ("Ubatiba", "Ponta Negra"),
    ("Cova da Onca", "Ubatiba"),
    ("Ubatiba", "Cova da Onca"),
    ("Itaipuacu", "Ponta Negra"),
    ("Ponta Negra", "Itaipuacu"),
    ("Ponta Negra", "Cova da Onca"),
    ("Cova da Onca", "Ponta Negra"),
]

# Faixa de custos aleatorios atribuidos as arestas na criacao da rede.
CUSTO_MINIMO = 10
CUSTO_MAXIMO = 50
