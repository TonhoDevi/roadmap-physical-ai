"""
Autograd: Diferenciação Automática em PyTorch
==============================================

Conceitos abordados:
  - Tensor com requires_grad=True para rastreamento de gradientes
  - Função backward() para calcular derivadas
  - Visualização de como gradientes fluem através de operações
  - Limpeza de gradientes (zero_grad)

Instruções:
  1. Execute este script para ver exemplos de cálculo de gradientes
  2. Modifique as funções e observe como os gradientes mudam
  3. Tente criar suas próprias funções matemáticas

Conceito fundamental:
  - Autograd rastreia todas as operações em um tensor com requires_grad=True
  - backward() calcula d(output)/d(input) automaticamente
  - Útil para treinar redes neurais!
"""

import torch

print("=" * 70)
print("AUTOGRAD: DIFERENCIAÇÃO AUTOMÁTICA")
print("=" * 70)

# ============================================================================
# PARTE 1: Gradiente de uma Função Simples
# ============================================================================

print("\n1. GRADIENTE DE y = x²")
print("-" * 70)

# Criar tensor com requires_grad=True
# Isso diz ao PyTorch que queremos calcular gradientes com respeito a x
x = torch.tensor(3.0, requires_grad=True)

print(f"x = {x.item()}")
print(f"requires_grad = {x.requires_grad}")

# Forward pass: calcular y
y = x ** 2

print(f"\ny = x² = {y.item()}")

# Backward pass: calcular dy/dx
# dy/dx = 2x, então em x=3, dy/dx = 6
y.backward()

print(f"\nGradiente (dy/dx): {x.grad.item()}")
print(f"Esperado: 2 × 3 = 6 ✓")

# ============================================================================
# PARTE 2: Gradiente de uma Função Mais Complexa
# ============================================================================

print("\n" + "=" * 70)
print("2. GRADIENTE DE f(x) = 2x² + x³")
print("-" * 70)

# Criar novo tensor (precisa fazer isso porque x.grad foi acumulado)
x2 = torch.tensor(4.0, requires_grad=True)

print(f"x = {x2.item()}")

# Forward pass
y2 = 2 * x2**2 + x2**3

print(f"f(x) = 2x² + x³ = {y2.item()}")

# Backward pass
# df/dx = 4x + 3x²
# Em x=4: df/dx = 4(4) + 3(16) = 16 + 48 = 64
y2.backward()

print(f"\nGradiente (df/dx): {x2.grad.item()}")
print(f"Esperado: 4×4 + 3×4² = 16 + 48 = 64 ✓")

# ============================================================================
# PARTE 3: Gradiente com Múltiplas Variáveis
# ============================================================================

print("\n" + "=" * 70)
print("3. GRADIENTE COM MÚLTIPLAS VARIÁVEIS")
print("-" * 70)

# Criar múltiplas variáveis independentes
a = torch.tensor(2.0, requires_grad=True)
b = torch.tensor(3.0, requires_grad=True)

print(f"a = {a.item()}")
print(f"b = {b.item()}")

# Forward pass: z = a² + 2ab + b²
z = a**2 + 2*a*b + b**2

print(f"z = a² + 2ab + b² = {z.item()}")

# Backward pass
z.backward()

print(f"\nGradiente com respeito a a (∂z/∂a): {a.grad.item()}")
print(f"Gradiente com respeito a b (∂z/∂b): {b.grad.item()}")

# ============================================================================
# PARTE 4: Manipulação Manual de Gradientes
# ============================================================================

print("\n" + "=" * 70)
print("4. MANIPULAÇÃO MANUAL DE GRADIENTES")
print("-" * 70)

# Criar tensor
x3 = torch.tensor(5.0, requires_grad=True)

for i in range(3):
    # Forward pass
    y3 = x3 ** 2
    
    # Backward pass
    if x3.grad is not None:
        x3.grad.zero_()  # Limpar gradiente anterior
    
    y3.backward()
    
    print(f"Iteração {i+1}:")
    print(f"  x = {x3.item():.4f}, y = {y3.item():.4f}, dy/dx = {x3.grad.item():.4f}")

# ============================================================================
# PARTE 5: Desabilitar Rastreamento de Gradientes
# ============================================================================

print("\n" + "=" * 70)
print("5. DESABILITAR RASTREAMENTO DE GRADIENTES")
print("-" * 70)

x4 = torch.tensor(7.0, requires_grad=True)

print(f"Com rastreamento (requires_grad=True):")
print(f"  x.requires_grad = {x4.requires_grad}")

y4 = x4 ** 2
y4.backward()
print(f"  Gradiente calculado: {x4.grad.item()}")

# Usar torch.no_grad() para desabilitar rastreamento
print(f"\nSem rastreamento (torch.no_grad()):")
x4.grad.zero_()
with torch.no_grad():
    y4_no_grad = x4 ** 2
    print(f"  Operação realizada, mas sem rastreamento")
    print(f"  y4_no_grad.requires_grad = {y4_no_grad.requires_grad}")

# ============================================================================
# VISUALIZAÇÃO: Computational Graph
# ============================================================================

print("\n" + "=" * 70)
print("6. VISUALIZAÇÃO: COMO FUNCIONA O COMPUTATIONAL GRAPH")
print("-" * 70)

print("""
Quando você executa:
    x = torch.tensor(3.0, requires_grad=True)
    y = x ** 2
    y.backward()

PyTorch constrói um "computational graph" (grafo de computação):

    INPUT (x=3.0)
        ↓
    OPERATION (x²)
        ↓
    OUTPUT (y=9.0)

Quando você chama y.backward():
    1. Começa do output (y=9.0)
    2. Aplica a regra da cadeia (chain rule)
    3. Calcula dy/dx = 2x = 6.0
    4. Armazena em x.grad

Este é o princípio por trás do treinamento de redes neurais!
""")

# ============================================================================
# EXERCÍCIO
# ============================================================================

print("\n" + "=" * 70)
print("EXERCÍCIO")
print("=" * 70)

print("""
1. Crie uma função f(x) = sin(x) + cos(x) com requires_grad=True
2. Calcule o gradiente em x = π/4
3. Crie uma função com duas variáveis g(x, y) = x*y + x²
4. Calcule ∂g/∂x e ∂g/∂y em x=2, y=3

Dica: Use torch.sin(), torch.cos(), torch.pi
""")
