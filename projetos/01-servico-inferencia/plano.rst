P1 — Serviço de inferência
=========================

`Índice <../../README.md>`_ • `Fase 1 <../../fases/01-deep-learning/guia.rst>`_

Problema e escopo
----------------
Servir um classificador pequeno de imagens com contrato estável, aproveitando
experiência backend. MVP: dataset público licenciado, uma tarefa, um modelo
PyTorch, API FastAPI, cliente/orquestrador Spring Boot e Docker.
Não incluir autenticação corporativa, Kubernetes ou treinamento distribuído.

Arquitetura
-----------
Dataset → pré-processamento → treino/validação → artefato versionado →
FastAPI → cliente Spring. Cliente envia imagem; resposta inclui classe,
confiança e versão do modelo. Manter pré-processamento idêntico no treino e serviço.

Plano de execução
-----------------
* [ ] Documentar origem, licença, splits e tamanho do dataset.
* [ ] Fixar baseline simples e métrica primária (accuracy; macro-F1 se desbalanceado).
* [ ] Treinar modelo, registrar curvas, seed, configuração e checkpoint.
* [ ] Avaliar no conjunto de teste reservado e comparar baseline/final.
* [ ] Implementar healthcheck e inferência com schema e erros previsíveis.
* [ ] Criar cliente Spring com timeout e propagação de erros sem dados sensíveis.
* [ ] Empacotar componentes e registrar comandos reais de execução e testes.
* [ ] Medir latência e gravar demo de 2–4 minutos.

Validação e métricas
-------------------
Testar normalização, shapes, recarga do modelo, inferência e contrato entre serviços.
Cobrir imagem inválida, payload excessivo, timeout e indisponibilidade.
Limitar tamanho/dimensões de imagem e rejeitar formato inesperado antes de processar.
Não aceitar caminho de arquivo ou URL arbitrária como entrada do servidor.

Medir p50/p95 fim a fim no cliente após aquecimento, com número de requisições,
concorrência, hardware, tamanho de entrada e taxa de erro documentados.
Medir tempo do modelo separadamente quando útil; não apresentá-lo como latência total.
Definir meta de qualidade/latência após o baseline, antes de otimizar.

Definition of Done
------------------
* [ ] README em inglês permite instalar, treinar, servir e testar do zero.
* [ ] Baseline e resultado final comparáveis, sem vazamento de dados.
* [ ] Validação de entrada, tratamento de erro e testes passam.
* [ ] p50/p95 e protocolo de carga publicados, sem esconder erros.
* [ ] Modelo/dataset têm origem e licença; artefatos grandes ficam fora do Git.
* [ ] Demo, arquitetura, limitações e link do commit registrados.

Redução de escopo: rede menor em CPU, dataset menor e cliente Spring sem UI.
Saída: explicar o ciclo completo sem tutorial.
