"""
Tensores Básicos em PyTorch
============================

Este módulo explora como criar, acessar e manipular tensores.

Conceitos abordados:
  - Criação de tensores
  - Indexação e slicing
  - Operações de reshaping
  - Tipos de dados (dtype)

Instruções:
  1. Execute o script e observe como tensores são criados
  2. Modifique shapes e tipos de dados
  3. Experimente slicing e indexação
"""

import torch

print("=" * 70)
print("TENSORES BÁSICOS EM PYTORCH")
print("=" * 70)

# ============================================================================
# 1. Criação de Tensores
# ============================================================================

print("\n1. CRIAÇÃO DE TENSORES")
print("-" * 70)

# a) Tensor vazio (valores aleatórios não inicializados)
t1 = torch.empty(2, 3)
print(f"Tensor vazio (2×3):\n{t1}")

# b) Tensor de zeros
t2 = torch.zeros(3, 2)
print(f"\nTensor de zeros (3×2):\n{t2}")

# c) Tensor de uns
t3 = torch.ones(2, 2)
print(f"\nTensor de uns (2×2):\n{t3}")

# d) Tensor com valores específicos
t4 = torch.tensor([1, 2, 3, 4, 5])
print(f"\nTensor com valores [1,2,3,4,5]:\n{t4}")

# e) Tensor com intervalo (como numpy.arange)
t5 = torch.arange(0, 10, 2)
print(f"\nTensor com arange (0 a 10, passo 2):\n{t5}")

# f) Tensor com espaçamento linear
t6 = torch.linspace(0, 1, 5)
print(f"\nTensor linspace (0 a 1, 5 pontos):\n{t6}")

# ============================================================================
# 2. Tipos de Dados (dtype)
# ============================================================================

print("\n2. TIPOS DE DADOS (dtype)")
print("-" * 70)

t_int = torch.tensor([1, 2, 3], dtype=torch.int32)
print(f"Inteiro (int32): {t_int.dtype}")

t_float = torch.tensor([1.0, 2.0, 3.0], dtype=torch.float32)
print(f"Float (float32): {t_float.dtype}")

t_bool = torch.tensor([True, False, True], dtype=torch.bool)
print(f"Booleano (bool): {t_bool.dtype}")

# ============================================================================
# 3. Shape (Forma) e Reshape
# ============================================================================

print("\n3. SHAPE E RESHAPE")
print("-" * 70)

t_original = torch.arange(1, 7)
print(f"Tensor original: {t_original}")
print(f"  Shape: {t_original.shape}")

# Reshape para (2, 3)
t_reshaped = t_original.reshape(2, 3)
print(f"\nTensor reshaped para (2, 3):\n{t_reshaped}")
print(f"  Shape: {t_reshaped.shape}")

# Flatten (transformar em vetor 1D)
t_flattened = t_reshaped.flatten()
print(f"\nTensor flatten:\n{t_flattened}")
print(f"  Shape: {t_flattened.shape}")

# ============================================================================
# 4. Indexação e Slicing
# ============================================================================

print("\n4. INDEXAÇÃO E SLICING")
print("-" * 70)

matrix = torch.tensor([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
])
print(f"Matriz original:\n{matrix}")

# Acesso a um elemento
print(f"\nElemento [1, 2]: {matrix[1, 2]}")

# Acesso a uma linha
print(f"\nLinha 0: {matrix[0, :]}")

# Acesso a uma coluna
print(f"\nColuna 1: {matrix[:, 1]}")

# Slicing (sub-matriz)
print(f"\nSub-matriz [0:2, 1:3]:\n{matrix[0:2, 1:3]}")

# ============================================================================
# 5. Operações de Transformação
# ============================================================================

print("\n5. OPERAÇÕES DE TRANSFORMAÇÃO")
print("-" * 70)

t = torch.tensor([[1, 2], [3, 4]])
print(f"Tensor original:\n{t}")

# Transposta
print(f"\nTransposta:\n{t.T}")

# Squeeze (remove dimensões de tamanho 1)
t_unsqueezed = torch.tensor([[[1, 2]]])  # shape (1, 1, 2)
print(f"\nTensor com shape (1, 1, 2):\n{t_unsqueezed}")
print(f"  Shape: {t_unsqueezed.shape}")

t_squeezed = t_unsqueezed.squeeze()
print(f"\nDepois de squeeze():\n{t_squeezed}")
print(f"  Shape: {t_squeezed.shape}")

# Unsqueeze (adiciona uma dimensão)
t_new = torch.tensor([1, 2, 3])  # shape (3,)
print(f"\nTensor original shape: {t_new.shape}")
t_unsqueezed_new = t_new.unsqueeze(0)
print(f"Depois de unsqueeze(0): {t_unsqueezed_new.shape}")

# ============================================================================
# EXERCÍCIO
# ============================================================================

print("\n" + "=" * 70)
print("EXERCÍCIO")
print("=" * 70)

print("""
1. Crie um tensor 1D com valores de 1 a 12
2. Reshape-o para (3, 4)
3. Extraia a segunda linha
4. Extraia a terceira coluna
5. Calcule a soma de todos os elementos
6. Encontre o máximo valor
7. Normalize o tensor dividindo por seu máximo
""")
