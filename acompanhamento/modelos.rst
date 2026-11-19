Modelos de acompanhamento
========================

`Índice principal <../README.md>`_

Copiar os campos para uma issue ou registro do projeto. Substituir os campos
vazios por evidências reais; não marcar progresso por estimativa.
Neste repositório, registrar somente resumos próprios e links públicos
autorizados, sem documentos internos, credenciais ou dados pessoais.

Issue de execução
-----------------
:Fase/projeto: preencher
:Problema e usuário do resultado: preencher
:MVP e fora de escopo: preencher
:Repositório e commit: preencher quando existir
:Pré-requisitos/bloqueios: preencher
:Baseline: configuração e resultado inicial
:Meta: métrica, limiar e justificativa definidos antes de otimizar
:Validação: testes, dataset/split, cenários e protocolo
:Definition of Done: copiar checklist do plano correspondente
:Próxima ação: menor incremento demonstrável

* [ ] Escopo e critérios definidos.
* [ ] Implementação funcional.
* [ ] Testes e avaliação com falhas incluídas.
* [ ] README e demonstração reproduzíveis.
* [ ] Evidências revisadas antes de mover para Concluído.

Registro de experimento
-----------------------
:Data e identificador: preencher
:Hipótese e mudança isolada: preencher
:Commit e versões dos componentes: preencher
:Ambiente: SO, CPU/GPU, memória, dependências e simulador
:Dados: origem, licença, split, cenários e seeds
:Configuração e comando: valores e execução exatos, sem segredos
:Baseline e resultado: mesma métrica e protocolo
:Amostra: total, sucessos, falhas e política de exclusão justificada
:Qualidade: accuracy/F1/mAP ou sucesso, conforme projeto
:Desempenho: p50/p95, duração, hardware e carga
:Segurança: colisões, timeouts, paradas e violações de limites
:Artefatos: links autorizados para logs, métricas, pesos e vídeo
:Conclusão e limitações: hipótese sustentada ou refutada; próxima experiência

Resumo de material/assunto
--------------------------
:Título e referência: link, seção e data de consulta
:Conceito: explicação curta em palavras próprias
:Exemplo executado: comando/notebook e resultado
:Aplicação: fase, issue e componente do projeto
:Limitações/dúvidas: o que o material não resolve
:Próxima ação: experimento pequeno

Para paper: acrescentar hipótese, método, dataset, baseline, métricas,
limitações e requisitos de reprodução. Para glossário: termo em inglês,
significado e exemplo de uso no projeto, sem traduzir toda a documentação.

Decisão técnica
---------------
:Contexto: problema e restrições
:Alternativas: pelo menos a solução simples e a proposta
:Decisão e motivo: evidência, custo e risco
:Consequências: ganhos, limitações e reversibilidade
:Revisar quando: condição ou data

Retrospectiva quinzenal — 20 minutos
-----------------------------------
:Período/fase: preencher
:Entregas e evidências: links, não só horas estudadas
:Métricas e falhas: o que mudou desde a última revisão
:Manter: prática que ajudou
:Remover: curso, tarefa ou escopo sem retorno
:Antecipar: próximo conteúdo necessário à implementação
:Bloqueio e ação: responsável pela próxima ação e prazo realista
:Próxima quinzena: uma entrega principal e critério de saída

Post-mortem e publicação
-----------------------
:Problema e arquitetura: contexto e diagrama
:Esperado versus observado: sucesso e falha representativos
:Causa e evidência: separar hipótese de causa demonstrada
:Correção/prevenção: mudança e teste que impede regressão
:Limitações: o que permanece e riscos da simulação
:Reprodução: instalação, execução, testes e avaliação no README do projeto
:Comunicação: demo 2–4 min, explicação em inglês e resumo problema–decisão–resultado
