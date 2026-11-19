P5 — Agente de coleta em ambiente simulado
=========================================

`Índice <../../README.md>`_ • `Fase 5 <../../fases/05-physical-ai/guia.rst>`_

Objetivo e limites
------------------
Receber objetivo estruturado, identificar alvo, selecionar ação, navegar,
confirmar resultado e registrar evidências. MVP: coleta lógica ao aproximar-se
de objeto no simulador; braço/manipulação e linguagem natural são opcionais.
Não prometer capacidade física que só foi simulada.

Arquitetura
-----------
Objetivo validado → supervisor (máquina de estados/behavior tree) →
percepção P2 → navegação P4 → verificador → resultado.
Telemetria P3 e backend registram timeline correlacionada por mission_id.
Fixar versões dos componentes reutilizados e documentar contratos e frames.

Execução incremental
--------------------
* [ ] Definir classes de alvo, ações permitidas, condição de sucesso e orçamento de tempo.
* [ ] Construir baseline clássico e definir gargalos antes de considerar RL.
* [ ] Integrar percepção e seleção de alvo, rejeitando alvo ausente/ambíguo.
* [ ] Executar aproximação e verificar sucesso com observação após a ação,
  por exemplo distância ao alvo e confirmação do estado de coleta no simulador.
* [ ] Limitar velocidade, área de operação, tentativas e duração de ação/missão.
* [ ] Implementar parada e estado seguro independentes de backend/modelo de linguagem.
* [ ] Se usar linguagem natural, aceitar somente schema/ações autorizados;
  nunca converter texto em shell ou comando arbitrário de atuador.
* [ ] Congelar configuração e executar avaliação final.

Avaliação e segurança
--------------------
Usar **≥30 cenários distintos** versionados com posição do alvo, pose inicial,
obstáculos, iluminação/ruído, seed e resultado esperado. Incluir alvo ausente,
oclusão, rota bloqueada, detecção falsa, perda de sensor e timeout.
Separar cenários de desenvolvimento dos de avaliação; repetir seeds quando
possível e registrar todas as tentativas. Publicar sucessos/total, tempo,
tipos de falha, colisões e violações de limites.

Comparar com baseline sob o mesmo protocolo. Se RL for usado, registrar recompensa,
budget de treino, seeds, políticas/checkpoints e ganho/custo frente ao clássico;
se não for usado, justificar pela simplicidade e resultados.
Falha de percepção, conexão ou planejamento deve levar a retry limitado ou
estado seguro. Testar parada durante ação, cancelamento e objetivo inválido.

Definition of Done
------------------
* [ ] Perceber → planejar → agir → verificar demonstrado de ponta a ponta.
* [ ] ≥30 cenários avaliados, com sucesso e segurança contabilizados separadamente.
* [ ] Limites, parada, timeout e recuperação limitada testados.
* [ ] Logs/métricas/timeline permitem explicar sucessos e falhas.
* [ ] README reproduz setup, execução, testes e avaliação em ambiente limpo.
* [ ] Demo pública de 2–4 minutos, arquitetura e post-mortem com limitações publicados.

Conclusão: sistema reproduzível, medido e explicável, não só demo.
Próxima decisão: `revisão dos meses 6–12 <../../planos/revisao-6-12-meses.rst>`_.
