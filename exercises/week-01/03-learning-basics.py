"""
Aprendizado Básico: Manual vs. PyTorch
=======================================

Este módulo mostra como funciona o treinamento de um modelo simples
através de dois enfoques:

1. MANUAL: implementar o loop de treinamento do zero
2. PYTORCH: usar nn.Module, nn.Linear e torch.optim

Conceitos abordados:
  - Forward pass (previsão)
  - Loss function (medida de erro)
  - Backward pass (cálculo de gradientes)
  - Atualização de parâmetros
  - Learning rate e sua importância

Instruções:
  1. Execute para ver ambos os enfoques
  2. Observe como a loss diminui ao longo das epochs
  3. Modifique learning_rate e observe o efeito
"""

import torch
import torch.nn as nn

print("=" * 70)
print("APRENDIZADO BÁSICO: Manual vs. PyTorch")
print("=" * 70)

# ============================================================================
# PARTE 1: Treinamento MANUAL
# ============================================================================

print("\n1. TREINAMENTO MANUAL (do zero)")
print("-" * 70)

print("""
Loop de treinamento manual:
  1. Forward: previsão = x * w
  2. Loss: erro = (previsão - alvo)²
  3. Backward: calcular gradiente da loss com respeito a w
  4. Update: w = w - learning_rate * gradiente
  5. Zero_grad: limpar gradiente para próxima iteração
""")

# Inicializar peso que queremos aprender
w = torch.tensor(1.0, requires_grad=True)

# Dados
x = torch.tensor(2.0)
target = torch.tensor(234.0)

# Hiperparâmetro
learning_rate = 0.1

print(f"\nInitial: w={w.item():.4f}, target={target.item()}")

# Treinamento
for epoch in range(16):
    # 1. Forward: fazer a previsão
    prediction = x * w
    
    # 2. Loss: medir o erro (MSE - Mean Squared Error)
    loss = (prediction - target) ** 2
    
    # 3. Backward: calcular o gradiente
    # Se já temos gradiente anterior, limpar
    if w.grad is not None:
        w.grad.zero_()
    
    loss.backward()
    
    # 4. Update: atualizar o peso (descida do gradiente)
    with torch.no_grad():
        w -= learning_rate * w.grad
    
    if epoch % 3 == 0 or epoch == 15:
        print(
            f"Epoch {epoch + 1:02d} | "
            f"w={w.item():.4f} | "
            f"pred={prediction.item():.4f} | "
            f"loss={loss.item():.4f}"
        )

print(f"\nPeso final: w={w.item():.4f}")
print(f"Esperado: w={target.item() / x.item():.4f} (234/2 = 117)")

# ============================================================================
# PARTE 2: Treinamento com PyTorch (Abordagem Padrão)
# ============================================================================

print("\n" + "=" * 70)
print("2. TREINAMENTO PYTORCH (abordagem padrão)")
print("-" * 70)

print("""
PyTorch fornece abstrações para simplificar o treinamento:
  - nn.Linear: camada de regressão linear
  - nn.MSELoss: função de perda
  - torch.optim.SGD: otimizador (Stochastic Gradient Descent)
""")

# 1. Criar modelo
model = nn.Linear(
    in_features=1,
    out_features=1
)

# 2. Função de perda
loss_function = nn.MSELoss()

# 3. Otimizador
optimizer = torch.optim.SGD(
    model.parameters(),
    lr=0.01
)

# 4. Dados (precisa estar em formato 2D para nn.Linear)
x_train = torch.tensor([[2.0]])
target_train = torch.tensor([[10.0]])

print(f"\nInitial: weight={model.weight.item():.4f}, bias={model.bias.item():.4f}")

# 5. Treinamento
for epoch in range(100):
    # 1. Zero dos gradientes
    optimizer.zero_grad()
    
    # 2. Forward
    prediction = model(x_train)
    
    # 3. Calcula a loss
    loss = loss_function(prediction, target_train)
    
    # 4. Backward (calcula os gradientes)
    loss.backward()
    
    # 5. Atualiza os parâmetros
    optimizer.step()
    
    if (epoch + 1) % 20 == 0 or epoch == 0:
        print(
            f"Epoch {epoch + 1:03d} | "
            f"weight={model.weight.item():.4f} | "
            f"bias={model.bias.item():.4f} | "
            f"loss={loss.item():.6f}"
        )

print(f"\nPeso final: w={model.weight.item():.4f}, b={model.bias.item():.4f}")

# ============================================================================
# PARTE 3: Comparação dos Dois Enfoques
# ============================================================================

print("\n" + "=" * 70)
print("3. COMPARAÇÃO")
print("-" * 70)

print("""
MANUAL:
  ✓ Você entende cada passo
  ✗ Muito código para casos simples
  ✗ Fácil cometer erros

PYTORCH:
  ✓ Código limpo e conciso
  ✓ Abstrações reutilizáveis
  ✓ Otimizações automáticas
  ✗ Precisa entender as abstrações

RECOMENDAÇÃO:
  Sempre use PyTorch (ou TensorFlow, etc)!
  Mas entenda o que está acontecendo por baixo.
""")

# ============================================================================
# PARTE 4: Importância do Learning Rate
# ============================================================================

print("\n" + "=" * 70)
print("4. IMPORTÂNCIA DO LEARNING RATE")
print("-" * 70)

print("""
O learning_rate controla o tamanho dos passos na descida do gradiente:

  w_novo = w_atual - learning_rate * gradiente

Learning rate MUITO ALTO:
  - Passos enormes
  - Pode não convergir (oscilar ou divergir)
  - Loss aumenta ao invés de diminuir

Learning rate MUITO BAIXO:
  - Passos pequenos
  - Converge lentamente
  - Muitas iterações necessárias

Valor típico: 0.01 a 0.1 (varia muito!)
""")

# ============================================================================
# EXERCÍCIO
# ============================================================================

print("\n" + "=" * 70)
print("EXERCÍCIO")
print("=" * 70)

print("""
1. Modifique o learning_rate no treinamento manual e observe:
   - learning_rate = 0.01 (muito baixo?)
   - learning_rate = 1.0  (muito alto?)
   - learning_rate = 0.1  (bom ponto médio)

2. Treine o modelo PyTorch com múltiplos pontos de dados:
   x = [[1], [2], [3]]
   y = [[3], [5], [7]]
   
3. Qual é a relação linear entre x e y?
   Dica: y = ax + b, encontre a e b

4. Use o modelo treinado para fazer previsão em x=4
   Qual é o y esperado?
""")
