"""
Estrutura de Exercícios e Experimentos - Physical AI
=====================================================

Esta pasta contém materiais didáticos e experimentos para aprender
Deep Learning, Computer Vision e Physical AI.

ESTRUTURA
=========

exercises/week-01/
  └─ Material didático - conceitos fundamentais
  
experiments/linear-regression/
  └─ Primeiro experimento completo

EXERCÍCIOS (exercises/week-01/)
===============================

Os exercícios são organizados sequencialmente. Execute nesta ordem:

1. 00-pytorch-intro.py
   - Introdução ao PyTorch e NumPy
   - Shapes (formas) de arrays e tensores
   - Operações básicas (soma, multiplicação, produto matricial)
   - Redução de dimensionalidade (mean, sum, max)
   
   Objetivo: Entender as estruturas de dados fundamentais
   Tempo: ~15 minutos
   
   Como executar:
     python exercises/week-01/00-pytorch-intro.py

2. 01-tensor-basics.py
   - Criação de tensores (empty, zeros, ones, arange, linspace)
   - Tipos de dados (dtype)
   - Reshape e flatten
   - Indexação e slicing
   
   Objetivo: Manipular tensores com precisão
   Tempo: ~20 minutos
   
   Como executar:
     python exercises/week-01/01-tensor-basics.py

3. 02-autograd-basics.py
   - Diferenciação automática com requires_grad
   - Função backward() para calcular gradientes
   - Computational graph
   - Limpeza de gradientes com zero_grad()
   
   Objetivo: Entender como PyTorch calcula derivadas
   Tempo: ~25 minutos
   
   Como executar:
     python exercises/week-01/02-autograd-basics.py
     
   IMPORTANTE: Este é o conceito mais fundamental!
   Autograd é a base de todo treinamento de redes neurais.

4. 03-learning-basics.py
   - Loop de treinamento manual (do zero)
   - Forward pass, loss, backward, update
   - Comparação com PyTorch (nn.Linear, optimizer)
   - Importância do learning rate
   
   Objetivo: Entender o processo de aprendizagem
   Tempo: ~30 minutos
   
   Como executar:
     python exercises/week-01/03-learning-basics.py

5. 04-linear-basics.py
   - Treinamento completo de regressão linear
   - Preparação de dados
   - Salvamento do modelo
   - Avaliação e validação
   
   Objetivo: Treinar seu primeiro modelo!
   Tempo: ~40 minutos
   
   Como executar:
     python exercises/week-01/04-linear-basics.py

EXPERIMENTOS (experiments/linear-regression/)
==============================================

Primeiro experimento completo com estrutura profissional.

Arquivos:
  - train.py      : Script de treinamento
  - inference.py  : Script de inferência
  - checkpoints/  : Modelos treinados (em .gitignore)
  - results/      : Resultados e logs

Como começar:

1. Treine o modelo:
   python experiments/linear-regression/train.py
   
2. Use o modelo para fazer predições:
   python experiments/linear-regression/inference.py

Notas importantes:
  - Arquivos .pth (modelos) NÃO são commitados
  - Estão em .gitignore por design
  - Em produção, apenas train.py e inference.py seriam necessários
  
PROGRESSO RECOMENDADO
======================

Semana 1:
  ✓ Fazer todos os 5 exercícios (2-3h)
  ✓ Rodá-los múltiplas vezes
  ✓ Modificar hiperparâmetros e observar efeitos
  ✓ Fazer os exercícios propostos

Semana 2:
  ✓ Revisar autograd-basics.py até dominar
  ✓ Treinar experimento linear-regression
  ✓ Modificar dados e retrainer
  ✓ Começar convolutional neural networks (próxima fase)

DICAS DE ESTUDO
===============

1. EXECUTE E BRINQUE
   - Não apenas leia! Execute os scripts
   - Modifique os valores e veja o que acontece
   - Erros são oportunidades de aprendizado

2. ENTENDA O AUTOGRAD
   - Este é o conceito mais importante
   - Leia 02-autograd-basics.py várias vezes
   - Desenhe o computational graph em papel

3. GRADIENTES E OTIMIZAÇÃO
   - Visualize como os gradientes mudam os parâmetros
   - Teste diferentes learning rates
   - Observe convergência/divergência

4. PRÓXIMAS FASES
   - Computer Vision (fase 02)
   - ROS2 e C++ (fase 03)
   - Simulação (fase 04)
   - Physical AI (fase 05)

REFERÊNCIAS
===========

- PyTorch Official: https://pytorch.org/docs
- Deep Learning Book: http://deeplearningbook.org/
- Autograd Mechanics: https://pytorch.org/tutorials/beginner/blitz/autograd_tutorial.html

TROUBLESHOOTING
===============

Problema: ModuleNotFoundError: No module named 'torch'
Solução: 
  pip install torch torchvision torchaudio

Problema: Gradientes são None
Solução:
  Certifique-se de que requires_grad=True está set no tensor

Problema: Loss não diminui
Solução:
  - Reduza learning_rate
  - Verifique dados (estão normalizados?)
  - Aumente número de epochs

Dúvidas? Consulte os comentários no código dos exercícios!
"""

# Nota: Este é um arquivo de documentação
# Não execute como Python! É um guia de texto.

# Para ver este arquivo formatado:
#   cat README.py
# ou abra em um editor de texto
