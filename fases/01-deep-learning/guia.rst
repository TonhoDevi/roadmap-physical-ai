Fase 1 — PyTorch e Deep Learning
==============================

`Índice principal <../../README.md>`_ • Dias 1–30 •
`Projeto 1 <../../projetos/01-servico-inferencia/plano.rst>`_

Objetivo e pré-requisitos
------------------------
Transformar a base de Python e álgebra linear em um pipeline de treino,
validação e inferência. Preparar o `ambiente <../../planos/ambiente.rst>`_.
Não refazer um curso genérico de programação.

Execução
--------
* [ ] Semana 1: concluir Agentic Thinking 101 e Building Apps with AI;
  assistir MCP Explained, Agentic Tools e Prompt Injection, se disponíveis.
  São contexto complementar, não pré-requisito para começar PyTorch.
* [ ] Revisar NumPy: shapes, eixos, broadcasting, produto matricial e normalização.
* [ ] Executar notebook com treino, validação e salvamento de modelo.
* [ ] Semana 2: reimplementar o pipeline sem copiar o tutorial; separar dados.
* [ ] Registrar loss/accuracy de treino e validação e explicar overfitting.
* [ ] Configurar seed, dependências e parâmetros; testar pré-processamento e inferência.
* [ ] Semanas 3–4: entregar P1, medir p50/p95 e gravar demonstração.

Resumos dos assuntos
--------------------
* **Tensores e autograd:** tensores carregam dados e gradientes; shapes devem
  ser verificados em cada fronteira. Autograd deriva a loss para atualizar pesos.
* **Treino:** forward, loss, zerar gradientes, backward e passo do otimizador.
  O modo de treino difere de avaliação em camadas como dropout e batch normalization.
* **Validação:** escolhe configurações sem ajustar pesos. Teste é reservado
  para avaliação final; não ajustar hiperparâmetros sobre ele.
* **Overfitting:** melhorar treino e piorar validação sugere memorização;
  investigar vazamento, regularização, augmentations e tamanho do modelo.
* **Reprodutibilidade:** seed ajuda, mas não garante determinismo em toda GPU.
  Registrar hardware, versões, configuração e variação entre execuções.
* **Deployment:** carregar pesos de origem confiável, aplicar o mesmo
  pré-processamento e usar modo de avaliação sem cálculo de gradientes.

Materiais e saída
-----------------
Priorizar `PyTorch Tutorials e Deep Learning <../../materiais/catalogo.rst>`_.
Transformers e geração ficam para aprofundamento, não bloqueiam P1.

* [ ] Explico treino e overfitting sem roteiro.
* [ ] Treino, salvo, recarrego e sirvo o modelo sem tutorial passo a passo.
* [ ] P1 possui baseline, testes, comandos reproduzíveis e demo de 2–4 minutos.

Se travar, use dataset e rede menores, CPU e cliente Spring mínimo.
Não elimine validação nem avaliação.

Próxima: `Fase 2 <../02-visao-computacional/guia.rst>`_.
