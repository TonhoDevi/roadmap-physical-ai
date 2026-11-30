"""
Introdução ao PyTorch e NumPy
==============================

Este módulo introduz os conceitos básicos de arrays com NumPy e tensores com PyTorch.

Conceitos abordados:
  - Escalares, vetores e matrizes em NumPy
  - Tensores em PyTorch
  - Operações básicas (soma, multiplicação elemento a elemento, produto matricial)
  - Redução de dimensionalidade (mean, sum, max)

Instruções:
  1. Execute este script para ver exemplos de arrays e tensores
  2. Modifique os valores e observe como as operações mudam
  3. Explore as formas (shapes) dos diferentes arrays
"""

import numpy as np
import torch

# ============================================================================
# PARTE 1: NumPy - Arrays
# ============================================================================

print("=" * 70)
print("PARTE 1: NumPy - Shapes (Formas)")
print("=" * 70)

# Escalar (0D): apenas um número
a = np.array(5)
print(f"\nEscalar: {a}")
print(f"  Shape: {a.shape}  → sem dimensões")

# Vetor (1D): sequência de números em uma linha
b = np.array([1, 2, 3])
print(f"\nVetor: {b}")
print(f"  Shape: {b.shape}  → 3 elementos em 1 dimensão")

# Matriz (2D): grade de números em linhas e colunas
c = np.array([
    [1, 2, 3],
    [4, 5, 6]
])
print(f"\nMatriz:\n{c}")
print(f"  Shape: {c.shape}  → 2 linhas × 3 colunas")

# Tensor 3D
x = np.array([
    [10, 20],
    [30, 40],
    [50, 60]
])
print(f"\nTensor 3D:\n{x}")
print(f"  Shape: {x.shape}  → 3 linhas × 2 colunas")

# ============================================================================
# PARTE 2: PyTorch - Tensores
# ============================================================================

print("\n" + "=" * 70)
print("PARTE 2: PyTorch - Operações com Tensores")
print("=" * 70)

A = torch.tensor([
    [1., 2.],
    [3., 4.]
])

B = torch.tensor([
    [5., 6.],
    [7., 8.]
])

print(f"\nTensor A:\n{A}")
print(f"Tensor B:\n{B}")

# 1. Soma: adiciona elemento por elemento
print("\n1. SOMA (elemento por elemento):")
print(A + B)

# 2. Multiplicação elemento por elemento (Hadamard product)
print("\n2. MULTIPLICAÇÃO ELEMENTO A ELEMENTO (Hadamard product):")
print(A * B)

# 3. Produto matricial (matrix multiplication)
print("\n3. PRODUTO MATRICIAL (A @ B):")
print(A @ B)

# ============================================================================
# PARTE 3: Redução de Dimensionalidade
# ============================================================================

print("\n" + "=" * 70)
print("PARTE 3: Redução de Dimensionalidade")
print("=" * 70)

print(f"\nTensor A:\n{A}")
print(f"Média de todos os elementos: {A.mean():.4f}")
print(f"Soma de todos os elementos: {A.sum():.4f}")
print(f"Máximo valor: {A.max():.4f}")

# ============================================================================
# EXERCÍCIO
# ============================================================================

print("\n" + "=" * 70)
print("EXERCÍCIO")
print("=" * 70)

print("""
1. Crie dois tensores C e D com valores diferentes de A e B
2. Calcule:
   - C + D
   - C * D (elemento a elemento)
   - C @ D (produto matricial)
3. Qual é a diferença entre multiplicação elemento a elemento e produto matricial?
4. Verifique o shape de cada resultado
""")
