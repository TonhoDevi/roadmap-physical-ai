"""
Treinamento de Regressão Linear - Experimento Completo
========================================================

Este é o primeiro experimento completo da série Physical AI.

Objetivo:
  Treinar um modelo de regressão linear em um dataset de múltiplos pontos
  e avaliar sua capacidade de generalização.

Estrutura do script:
  1. Configuração e seeds
  2. Carregamento/criação de dados
  3. Definição do modelo
  4. Loop de treinamento
  5. Avaliação e validação
  6. Salvamento do modelo

Como executar:
  python experiments/linear-regression/train.py

Output esperado:
  - Arquivos salvos em: experiments/linear-regression/checkpoints/
  - Modelo: model_epoch_1000.pth
  - Logs: training_log.txt (opcional)

Notas:
  - Modelos (.pth) não são commitados (estão em .gitignore)
  - Coloque dados em: experiments/linear-regression/data/
  - Resultados em: experiments/linear-regression/results/
"""

import torch
import torch.nn as nn
import os
from pathlib import Path

# ============================================================================
# 1. CONFIGURAÇÃO
# ============================================================================

print("=" * 70)
print("TREINAMENTO: REGRESSÃO LINEAR")
print("=" * 70)

# Seed para reprodutibilidade
torch.manual_seed(42)

# Hiperparâmetros
CONFIG = {
    "batch_size": 5,
    "learning_rate": 0.01,
    "num_epochs": 1000,
    "input_size": 1,
    "output_size": 1,
}

print(f"\nConfigurações:")
for key, value in CONFIG.items():
    print(f"  {key}: {value}")

# Criar diretórios necessários
checkpoint_dir = Path("experiments/linear-regression/checkpoints")
results_dir = Path("experiments/linear-regression/results")

checkpoint_dir.mkdir(parents=True, exist_ok=True)
results_dir.mkdir(parents=True, exist_ok=True)

print(f"\n✓ Diretórios criados")
print(f"  Checkpoints: {checkpoint_dir}")
print(f"  Resultados: {results_dir}")

# ============================================================================
# 2. DADOS DE TREINAMENTO
# ============================================================================

print("\n" + "=" * 70)
print("DADOS")
print("=" * 70)

# Dataset simples: relação linear y = 5x
# (Na prática, você carregaria de um arquivo ou API)

x_train = torch.tensor([
    [1.0],
    [2.0],
    [3.0],
    [4.0],
    [5.0]
], dtype=torch.float32)

y_train = torch.tensor([
    [5.0],
    [10.0],
    [15.0],
    [20.0],
    [25.0]
], dtype=torch.float32)

print(f"\nDados de treinamento:")
print(f"  Entrada (X): {x_train.squeeze().tolist()}")
print(f"  Saída (Y):   {y_train.squeeze().tolist()}")
print(f"  Relação real: y = 5*x")

# ============================================================================
# 3. MODELO
# ============================================================================

print("\n" + "=" * 70)
print("MODELO")
print("=" * 70)

# Regressão Linear: y = wx + b
model = nn.Linear(
    in_features=CONFIG["input_size"],
    out_features=CONFIG["output_size"]
)

print(f"\nArquitetura:")
print(f"  Input layer: {CONFIG['input_size']} feature(s)")
print(f"  Output layer: {CONFIG['output_size']} feature(s)")
print(f"  Total de parâmetros: {sum(p.numel() for p in model.parameters())}")

print(f"\nParâmetros iniciais:")
print(f"  Peso (w):  {model.weight.item():.6f}")
print(f"  Bias (b):  {model.bias.item():.6f}")

# ============================================================================
# 4. LOSS E OPTIMIZER
# ============================================================================

print("\n" + "=" * 70)
print("CONFIGURAÇÃO DE TREINAMENTO")
print("=" * 70)

criterion = nn.MSELoss()
optimizer = torch.optim.SGD(
    model.parameters(),
    lr=CONFIG["learning_rate"]
)

print(f"Loss function: Mean Squared Error (MSE)")
print(f"Optimizer: SGD (learning_rate={CONFIG['learning_rate']})")

# ============================================================================
# 5. TREINAMENTO
# ============================================================================

print("\n" + "=" * 70)
print("TREINAMENTO")
print("=" * 70)

# Para rastrear histórico de loss
training_loss_history = []

for epoch in range(CONFIG["num_epochs"]):
    # Forward pass
    outputs = model(x_train)
    loss = criterion(outputs, y_train)
    
    # Backward pass e otimização
    optimizer.zero_grad()
    loss.backward()
    optimizer.step()
    
    # Salvar loss para análise posterior
    training_loss_history.append(loss.item())
    
    # Print a cada 100 epochs
    if (epoch + 1) % 100 == 0:
        print(
            f"Epoch [{epoch + 1:4d}/{CONFIG['num_epochs']}] | "
            f"Loss: {loss.item():.6f} | "
            f"w={model.weight.item():.4f}, b={model.bias.item():.4f}"
        )

print("\n✓ Treinamento concluído")

# ============================================================================
# 6. AVALIAÇÃO
# ============================================================================

print("\n" + "=" * 70)
print("AVALIAÇÃO")
print("=" * 70)

model.eval()
with torch.no_grad():
    # Validação nos dados de treinamento
    train_predictions = model(x_train)
    train_loss = criterion(train_predictions, y_train)
    
    print(f"\nPerformance no dataset de treinamento:")
    print(f"  Loss: {train_loss.item():.6f}")
    print(f"  RMSE: {torch.sqrt(train_loss).item():.6f}")

print(f"\nParâmetros aprendidos:")
print(f"  Peso (w):  {model.weight.item():.4f}  (esperado: 5.0)")
print(f"  Bias (b):  {model.bias.item():.4f}  (esperado: 0.0)")

# ============================================================================
# 7. PREDIÇÕES EM DADOS NOVOS
# ============================================================================

print("\n" + "=" * 70)
print("PREDIÇÕES EM DADOS NOVOS")
print("=" * 70)

# Testar generalizaçãoo em dados não vistos
x_test = torch.tensor([[6.0], [7.0], [8.0]], dtype=torch.float32)
y_test_expected = torch.tensor([[30.0], [35.0], [40.0]], dtype=torch.float32)

with torch.no_grad():
    y_test_pred = model(x_test)
    test_loss = criterion(y_test_pred, y_test_expected)

print(f"\nValidação em dados novos:")
print(f"  x=6 → pred={y_test_pred[0].item():.4f}, esperado={y_test_expected[0].item():.4f}")
print(f"  x=7 → pred={y_test_pred[1].item():.4f}, esperado={y_test_expected[1].item():.4f}")
print(f"  x=8 → pred={y_test_pred[2].item():.4f}, esperado={y_test_expected[2].item():.4f}")
print(f"  Test Loss: {test_loss.item():.6f}")

# ============================================================================
# 8. SALVAMENTO DO MODELO
# ============================================================================

print("\n" + "=" * 70)
print("SALVAMENTO DO MODELO")
print("=" * 70)

# Salvar state dict (parâmetros treinados)
checkpoint_path = checkpoint_dir / f"model_epoch_{CONFIG['num_epochs']}.pth"
torch.save(model.state_dict(), checkpoint_path)
print(f"\n✓ Modelo salvo: {checkpoint_path}")

# Salvar informações do treinamento (metadados)
metadata_path = checkpoint_dir / "training_metadata.txt"
with open(metadata_path, "w") as f:
    f.write("METADATA DO TREINAMENTO\n")
    f.write("=" * 70 + "\n")
    for key, value in CONFIG.items():
        f.write(f"{key}: {value}\n")
    f.write(f"\nParâmetros aprendidos:\n")
    f.write(f"  Peso (w): {model.weight.item():.6f}\n")
    f.write(f"  Bias (b): {model.bias.item():.6f}\n")
    f.write(f"\nFinal Loss: {loss.item():.6f}\n")
    f.write(f"Test Loss: {test_loss.item():.6f}\n")

print(f"✓ Metadados salvos: {metadata_path}")

# ============================================================================
# 9. RESUMO
# ============================================================================

print("\n" + "=" * 70)
print("RESUMO")
print("=" * 70)

print(f"""
Treinamento completo!

Resultados:
  ✓ Modelo treinado por {CONFIG['num_epochs']} epochs
  ✓ Loss final: {loss.item():.6f}
  ✓ Parâmetros: w={model.weight.item():.4f}, b={model.bias.item():.4f}

Próximos passos:
  1. Carregue o modelo com: experiments/linear-regression/inference.py
  2. Use para fazer predições em dados novos
  3. Estude os outputs para entender a generalização

Arquivos gerados:
  - {checkpoint_path}
  - {metadata_path}

Nota: Arquivos .pth estão em .gitignore (não fazer commit)
""")
