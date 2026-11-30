"""
Inferência com Modelo Treinado
===============================

Este script carrega um modelo treinado e faz predições em dados novos.

Objetivo:
  Demonstrar como carregar parâmetros de um modelo treinado
  e usá-lo para fazer inferência em produção.

Fluxo:
  1. Carregar o checkpoint do modelo treinado
  2. Criar a mesma arquitetura
  3. Restaurar os parâmetros
  4. Fazer predições em dados novos
  5. Comparar com valores esperados

Como executar:
  python experiments/linear-regression/inference.py

Pré-requisitos:
  - Ter executado train.py para gerar o checkpoint

Notas:
  - Em produção, apenas este script seria necessário
  - Não é necessário ter os dados de treinamento
  - Use torch.no_grad() para melhor performance (sem gradientes)
"""

import torch
import torch.nn as nn
from pathlib import Path

# ============================================================================
# 1. CONFIGURAÇÃO
# ============================================================================

print("=" * 70)
print("INFERÊNCIA: MODELO DE REGRESSÃO LINEAR")
print("=" * 70)

# Mesmo que foi usado no treinamento
MODEL_CONFIG = {
    "input_size": 1,
    "output_size": 1,
}

# Path do modelo treinado
checkpoint_path = Path("experiments/linear-regression/checkpoints/model_epoch_1000.pth")

print(f"\nCarregando modelo: {checkpoint_path}")

# Verificar se o arquivo existe
if not checkpoint_path.exists():
    print(f"\n❌ ERRO: Arquivo não encontrado: {checkpoint_path}")
    print(f"\nExecute train.py primeiro para gerar o modelo:")
    print(f"  python experiments/linear-regression/train.py")
    exit(1)

# ============================================================================
# 2. RECONSTRUIR MODELO
# ============================================================================

print("\n" + "=" * 70)
print("RECONSTRUÇÃO DO MODELO")
print("=" * 70)

# Recriamos a mesma arquitetura
# Importante: deve ser idêntica ao modelo de treinamento!
model = nn.Linear(
    in_features=MODEL_CONFIG["input_size"],
    out_features=MODEL_CONFIG["output_size"]
)

print(f"Arquitetura:")
print(f"  Input: {MODEL_CONFIG['input_size']}")
print(f"  Output: {MODEL_CONFIG['output_size']}")

# ============================================================================
# 3. CARREGAR PARÂMETROS
# ============================================================================

print("\n" + "=" * 70)
print("CARREGAMENTO DOS PARÂMETROS")
print("=" * 70)

# Carregar o state dict (parâmetros treinados)
state_dict = torch.load(checkpoint_path, weights_only=True)
model.load_state_dict(state_dict)

print(f"✓ Parâmetros carregados")

# Mostrar parâmetros
print(f"\nParâmetros treinados:")
print(f"  Peso (w):  {model.weight.item():.6f}")
print(f"  Bias (b):  {model.bias.item():.6f}")

# ============================================================================
# 4. MODO DE AVALIAÇÃO
# ============================================================================

print("\n" + "=" * 70)
print("CONFIGURAÇÃO PARA INFERÊNCIA")
print("=" * 70)

# Mudar para modo eval() - desabilita dropout e batch norm
model.eval()

print(f"✓ Modelo em modo de avaliação (eval)")

# ============================================================================
# 5. PREDIÇÕES
# ============================================================================

print("\n" + "=" * 70)
print("PREDIÇÕES")
print("=" * 70)

# Dados de teste (nunca foram vistos pelo modelo)
test_inputs = [
    {"x": 1.0, "expected": 5.0},
    {"x": 2.0, "expected": 10.0},
    {"x": 6.0, "expected": 30.0},
    {"x": 7.0, "expected": 35.0},
    {"x": 10.0, "expected": 50.0},
]

print(f"\nFazendo predições...")
print(f"{'x':>6} | {'Predição':>12} | {'Esperado':>12} | {'Erro':>10}")
print("-" * 50)

# torch.no_grad() desabilita cálculo de gradientes
# (melhora performance, pois não precisa rastrear operações)
with torch.no_grad():
    for item in test_inputs:
        x = item["x"]
        expected = item["expected"]
        
        # Preparar entrada (precisa ser 2D para nn.Linear)
        x_tensor = torch.tensor([[x]], dtype=torch.float32)
        
        # Fazer predição
        y_pred = model(x_tensor)
        y_pred_value = y_pred.item()
        
        # Calcular erro
        error = abs(y_pred_value - expected)
        
        print(f"{x:>6.1f} | {y_pred_value:>12.4f} | {expected:>12.4f} | {error:>10.4f}")

# ============================================================================
# 6. LOTE DE PREDIÇÕES
# ============================================================================

print("\n" + "=" * 70)
print("PREDIÇÃO EM LOTE")
print("=" * 70)

# Pode fazer múltiplas predições de uma vez
x_batch = torch.tensor([
    [1.0],
    [2.0],
    [3.0],
    [4.0],
    [5.0],
], dtype=torch.float32)

print(f"\nEntradas: {x_batch.squeeze().tolist()}")

with torch.no_grad():
    y_batch = model(x_batch)

print(f"Predições: {y_batch.squeeze().tolist()}")

# ============================================================================
# 7. INFORMAÇÕES DO MODELO
# ============================================================================

print("\n" + "=" * 70)
print("INFORMAÇÕES DO MODELO")
print("=" * 70)

# Carregar metadados se existirem
metadata_path = checkpoint_path.parent / "training_metadata.txt"
if metadata_path.exists():
    print(f"\nMetadados do treinamento:")
    print("-" * 70)
    with open(metadata_path, "r") as f:
        print(f.read())

# ============================================================================
# 8. RESUMO
# ============================================================================

print("\n" + "=" * 70)
print("RESUMO")
print("=" * 70)

print(f"""
✓ Inferência concluída com sucesso!

Modelo treinado:
  - Peso (w): {model.weight.item():.4f}
  - Bias (b): {model.bias.item():.4f}
  
Função aprendida: y ≈ {model.weight.item():.4f} * x + {model.bias.item():.4f}

Próximos passos:
  1. Integre este modelo em uma aplicação
  2. Teste com dados reais de produção
  3. Monitore performance ao longo do tempo

Nota: Em produção, apenas este script (ou um similar) seria executado.
      Os dados de treinamento não são necessários.
""")
