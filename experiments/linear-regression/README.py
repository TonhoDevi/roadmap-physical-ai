"""
Experimento: Regressão Linear
==============================

Este é o primeiro experimento completo da série Physical AI.

OBJETIVO
========

Demonstrar o pipeline completo de Machine Learning:
  1. Preparação de dados
  2. Definição de modelo
  3. Treinamento
  4. Avaliação
  5. Inferência em produção

ESTRUTURA
=========

experiments/linear-regression/
├── train.py               # Script de treinamento
├── inference.py           # Script de inferência
├── checkpoints/           # Modelos treinados (NÃO commitado)
│   ├── model_epoch_1000.pth
│   └── training_metadata.txt
├── results/               # Resultados e análises
└── README.py             # Este arquivo

QUICK START
===========

Passo 1: Treine o modelo
  $ cd experiments/linear-regression
  $ python train.py

Output esperado:
  Epoch [ 100/1000] | Loss: 123.456789 | w=4.5234, b=0.1234
  Epoch [ 200/1000] | Loss: 45.123456 | w=4.8123, b=0.0456
  ...
  Epoch [1000/1000] | Loss: 0.000123 | w=4.9999, b=0.0001

Passo 2: Teste o modelo
  $ python inference.py

Output esperado:
  x=6.0 | Predição: 29.9999 | Esperado: 30.0000 | Erro: 0.0001
  x=7.0 | Predição: 34.9999 | Esperado: 35.0000 | Erro: 0.0001

Pronto! Seu primeiro modelo treinado foi executado com sucesso.

CONCEITOS APRENDIDOS
====================

1. DADOS (train.py)
   - Tensor com múltiplos exemplos
   - Formato [batch_size, features]
   - Relação linear: y = 5x

2. MODELO (train.py)
   - nn.Linear: implementação de y = wx + b
   - Parâmetros: peso (w) e bias (b)
   - Arquitetura simples: 1 entrada → 1 saída

3. TREINAMENTO (train.py)
   - Forward pass: calcular predição
   - Loss: medir erro (MSE)
   - Backward pass: calcular gradientes (autograd!)
   - Optimizer step: atualizar parâmetros
   - Learning rate: controlar velocidade de aprendizagem

4. AVALIAÇÃO (train.py)
   - Train loss vs test loss
   - RMSE (Root Mean Squared Error)
   - Generalização em dados novos

5. INFERÊNCIA (inference.py)
   - Carregar modelo treinado
   - Mode eval(): desabilitar dropout/batch norm
   - torch.no_grad(): otimização de memória
   - Fazer predições em produção

ENTENDENDO O TREINAMENTO
========================

Fase 1 (Epochs 1-100):
  Loss cai rapidamente: 123.456 → 45.123
  Modelo aprende a tendência geral
  
Fase 2 (Epochs 100-500):
  Loss diminui lentamente: 45.123 → 0.1234
  Modelo refina os parâmetros
  
Fase 3 (Epochs 500-1000):
  Loss converge: 0.1234 → 0.000123
  Mudanças cada vez menores
  Modelo encontrou a solução ótima

Isto é típico do Machine Learning!

MODIFICAÇÕES PARA APRENDER
===========================

1. Modifique a relação dos dados:
   y = 3*x + 2  (ao invés de y = 5*x)
   - Treine novamente
   - Qual são os parâmetros aprendidos?
   - Deve aprender w≈3 e b≈2

2. Teste diferentes learning rates:
   lr = 0.001  (muito lento)
   lr = 0.01   (bom)
   lr = 0.1    (rápido)
   lr = 1.0    (pode divergir)
   - Qual converge melhor?
   - Qual é mais estável?

3. Mude o número de epochs:
   100, 500, 1000, 5000
   - Com 100 epochs, convergiu?
   - Com 5000 epochs, melhora?

4. Adicione mais dados:
   De 5 para 10, 20, 50 pontos
   - O modelo generaliza melhor?
   - Precisa de mais ou menos epochs?

5. Adicione ruído aos dados:
   y = 5*x + random noise
   - Como o modelo lida com isso?
   - Loss final aumenta?
   - Generalização muda?

COMPARAÇÃO COM EXERCÍCIOS
==========================

Exercício 04-linear-basics.py:
  - Versão simplificada
  - Excelente para aprendizagem
  - Código inline
  
Experimento train.py + inference.py:
  - Estrutura profissional
  - Separação de concerns
  - Pronto para produção
  - Salvamento de modelos e metadados

PRÓXIMOS PASSOS
===============

Fase 2 (Visão Computacional):
  - Convolutional Neural Networks (CNNs)
  - Image classification
  - Transfer learning

Fase 3 (ROS2 + C++):
  - Integrar modelos em robótica
  - Tempo real
  - Embedded systems

TROUBLESHOOTING
===============

P: Erro "FileNotFoundError: .../linear_model.pth"
R: Você tentou executar inference.py antes de train.py
   Solução: Execute train.py primeiro

P: Loss não diminui
R: Verifique:
   - Learning rate muito pequeno? Tente aumentar
   - Dados muito difíceis? Comece simples
   - Modelo quebrado? Teste com dados sintéticos

P: Modelo salvo em .pth, mas não aparece no git
R: Arquivos .pth estão em .gitignore
   Isto é proposital! Modelos grandes não devem ser commitados

RECURSOS
========

Documentação:
  - PyTorch: https://pytorch.org/docs
  - Autograd: https://pytorch.org/tutorials/beginner/blitz/autograd_tutorial.html
  - Training: https://pytorch.org/tutorials/beginner/basics/quickstart_tutorial.html

Este é o primeiro passo. Bem-vindo à jornada do Physical AI! 🚀
"""

# Para ver este arquivo:
#   cat experiments/linear-regression/README.py
# ou abra em um editor
