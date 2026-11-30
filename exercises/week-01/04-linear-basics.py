"""
Regressão Linear com PyTorch
=============================

Este módulo mostra como treinar um modelo de regressão linear completo
usando as ferramentas padrão do PyTorch.

Conceitos abordados:
  - Preparação de dados (dataset)
  - Criação de modelo com nn.Linear
  - Treinamento com otimizador
  - Avaliação do modelo treinado
  - Salvamento e carregamento de modelos

Fluxo:
  1. Dados: relação linear y = 5x (aproximadamente)
  2. Treinamento: ajustar os parâmetros
  3. Validação: testar em dados novos
  4. Salvamento: persistir o modelo treinado

Instruções:
  1. Execute para ver o treinamento completo
  2. Observe a convergência da loss
  3. Teste o modelo em dados novos
  4. Modifique o learning_rate ou número de epochs
"""

import torch
import torch.nn as nn

print("=" * 70)
print("REGRESSÃO LINEAR COM PYTORCH")
print("=" * 70)

# Para reprodutibilidade
torch.manual_seed(42)

# ============================================================================
# PARTE 1: Dados de Treinamento
# ============================================================================

print("\n1. PREPARAÇÃO DOS DADOS")
print("-" * 70)

# Dados: relação y = 5x (exato)
x_train = torch.tensor([
    [1.0],
    [2.0],
    [3.0],
    [4.0],
    [5.0]
])

y_train = torch.tensor([
    [5.0],
    [10.0],
    [15.0],
    [20.0],
    [25.0]
])

print(f"X (entrada): {x_train.squeeze().tolist()}")
print(f"Y (saída):   {y_train.squeeze().tolist()}")
print(f"\nRelação: y = 5*x (esperado)")

# ============================================================================
# PARTE 2: Definição do Modelo
# ============================================================================

print("\n2. DEFINIÇÃO DO MODELO")
print("-" * 70)

# Regressão linear: y = wx + b
model = nn.Linear(
    in_features=1,
    out_features=1
)

print(f"Arquitetura: Input(1) → Linear → Output(1)")
print(f"Parâmetros iniciais:")
print(f"  Peso (w):  {model.weight.item():.6f}")
print(f"  Bias (b):  {model.bias.item():.6f}")

# ============================================================================
# PARTE 3: Configuração do Treinamento
# ============================================================================

print("\n3. CONFIGURAÇÃO DO TREINAMENTO")
print("-" * 70)

# Função de perda
loss_function = nn.MSELoss()

# Otimizador (SGD = Stochastic Gradient Descent)
# lr = learning rate
optimizer = torch.optim.SGD(
    model.parameters(),
    lr=0.01
)

print(f"Loss function: MSE (Mean Squared Error)")
print(f"Optimizer: SGD (learning_rate=0.01)")
print(f"Num epochs: 1000")

# ============================================================================
# PARTE 4: Loop de Treinamento
# ============================================================================

print("\n4. TREINAMENTO")
print("-" * 70)

num_epochs = 1000

for epoch in range(num_epochs):
    # 1. Zero dos gradientes (limpar gradientes anteriores)
    optimizer.zero_grad()
    
    # 2. Forward pass: fazer previsões
    prediction = model(x_train)
    
    # 3. Calcula a loss
    loss = loss_function(prediction, y_train)
    
    # 4. Backward pass: calcular gradientes
    loss.backward()
    
    # 5. Atualizar parâmetros usando o otimizador
    optimizer.step()
    
    # Print status a cada 100 epochs
    if (epoch + 1) % 100 == 0:
        print(
            f"Epoch {epoch + 1:4d} | "
            f"Loss: {loss.item():.6f} | "
            f"w={model.weight.item():.4f}, b={model.bias.item():.4f}"
        )

# ============================================================================
# PARTE 5: Resultados do Treinamento
# ============================================================================

print("\n5. RESULTADOS DO TREINAMENTO")
print("-" * 70)

print(f"\nParâmetros aprendidos:")
print(f"  Peso (w):  {model.weight.item():.4f}  (esperado: 5.0)")
print(f"  Bias (b):  {model.bias.item():.4f}  (esperado: 0.0)")

# ============================================================================
# PARTE 6: Avaliação do Modelo
# ============================================================================

print("\n6. AVALIAÇÃO DO MODELO")
print("-" * 70)

# Mudar para modo de avaliação (eval mode)
model.eval()

# Testar em dados de validação (nunca visto durante treinamento)
x_val = torch.tensor([[6.0]])

# Usar torch.no_grad() para desabilitar cálculo de gradientes
# (não queremos atualizar o modelo durante validação)
with torch.no_grad():
    prediction_val = model(x_val)

print(f"\nValidação em x=6:")
print(f"  Previsão: {prediction_val.item():.4f}")
print(f"  Esperado: {6.0 * 5.0:.4f} (6*5)")
print(f"  Erro: {abs(prediction_val.item() - 30.0):.6f}")

# ============================================================================
# PARTE 7: Salvamento do Modelo
# ============================================================================

print("\n7. SALVAMENTO DO MODELO")
print("-" * 70)

# Salvar os parâmetros do modelo
# Nota: Não salvamos "linear_model.pth" aqui!
# Modelos vão para .gitignore
model_path = "linear_model.pth"

# Para este exemplo didático, mostrar o comando
print(f"Comando para salvar: torch.save(model.state_dict(), '{model_path}')")
print(f"Nota: Arquivos .pth estão em .gitignore (não fazer commit)")

# Se quiser realmente salvar para próximo exercício:
# torch.save(model.state_dict(), model_path)
# print(f"✓ Modelo salvo em {model_path}")

# ============================================================================
# PARTE 8: Visualização da Aprendizagem
# ============================================================================

print("\n8. VISUALIZAÇÃO DA APRENDIZAGEM")
print("-" * 70)

print("""
Ao longo dos epochs:
  Época 1-100:    Loss cai rapidamente (aprendizagem inicial)
  Época 100-500:  Loss diminui mais lentamente
  Época 500-1000: Loss convergiu (mudanças mínimas)

Isto é porque:
  1. Inicialmente, o modelo está muito errado
  2. Os gradientes guiam correções grandes
  3. Eventualmente, converge para a solução ótima

Este comportamento é típico do treinamento de redes neurais!
""")

# ============================================================================
# EXERCÍCIO
# ============================================================================

print("\n" + "=" * 70)
print("EXERCÍCIO")
print("=" * 70)

print("""
1. Modifique os dados para uma relação diferente:
   - Tente y = 3*x + 2
   - Treine o modelo
   - Qual são os parâmetros aprendidos?

2. Modifique o learning_rate:
   - Tente lr=0.001 (muito lento?)
   - Tente lr=0.1 (rápido demais?)
   - Qual lr converge melhor?

3. Adicione mais dados de treinamento (10, 20 pontos)
   - O modelo aprende melhor?
   - Precisa de mais epochs?

4. Teste o modelo em múltiplos pontos:
   - x = 7, 8, 9, 10
   - Compare com os valores esperados

5. Salve o modelo e carregue-o em outro script (veja 04-linear-inference.py)
""")
