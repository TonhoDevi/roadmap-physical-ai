Fase 5 — Physical AI e RL sob demanda
===================================

`Índice principal <../../README.md>`_ • Dias 121–180 •
`Capstone <../../projetos/05-capstone/plano.rst>`_

Objetivo e entrada
------------------
Integrar percepção, planejamento, ação e verificação em um ciclo fechado.
Entrada: missão autônoma medida e mecanismos de parada funcionando no P4.

Execução
--------
* [ ] Dias 121–135: definir tarefa, baseline clássico, contratos e cenários.
* [ ] Dias 136–150: integrar detecção, seleção de alvo e navegação.
* [ ] Dias 151–165: verificar resultado, tratar falhas e testar segurança.
* [ ] Dias 166–180: congelar configuração, avaliar ≥30 cenários e publicar evidências.

Resumos dos assuntos
--------------------
* **Ciclo fechado:** observar → estimar estado → escolher ação → executar →
  verificar. Comando enviado não prova objetivo atingido.
* **Planejamento clássico:** máquina de estados ou behavior tree permite
  decompor missão, limitar tentativas e explicar transições.
* **RL:** agente aprende política por observações, ações, recompensas e episódios.
  Reward mal definida pode premiar comportamentos indesejados.
* **Avaliação de RL:** separar seeds e cenários de treino/avaliação, comparar
  com baseline sob mesmo orçamento, medir variação e violações de segurança.
* **Sim-to-real:** diferenças de sensores, contato, dinâmica e latência impedem
  assumir transferência direta; domain randomization não elimina validação física.
* **Objetivo em linguagem natural:** opcional. Traduzir para schema com ações
  permitidas; rejeitar ambiguidades e nunca executar código/comandos livres
  gerados por modelo. Entrada estruturada é suficiente para o MVP.

Decisão sobre RL
---------------
Começar com solução clássica. Só experimentar RL se houver gargalo mensurado,
ambiente de treino viável e hipótese de ganho. Usar Gymnasium e uma implementação
de referência quando necessário; não treinar um algoritmo do zero por obrigação.
Se não superar o baseline ou aumentar risco/custo sem benefício, manter o clássico
e registrar a decisão. `Materiais de RL <../../materiais/catalogo.rst>`_.

Critério de conclusão dos seis meses
-----------------------------------
* [ ] Capstone percebe, planeja, age e verifica resultado em simulação.
* [ ] Limites de velocidade, timeout, parada e estado seguro foram testados.
* [ ] ≥30 cenários avaliados com sucesso, duração, falhas e configuração registrada.
* [ ] Outra pessoa consegue reproduzir a avaliação pelo README.
* [ ] Demo, arquitetura, limitações e post-mortem publicados.

Uma demo bonita sem avaliação não encerra a fase. Se necessário, coletar significa
aproximar-se de um alvo e confirmar coleta lógica no simulador; manipulação física
é extensão. Próxima: `Fase 6 <../06-portfolio/guia.rst>`_.
