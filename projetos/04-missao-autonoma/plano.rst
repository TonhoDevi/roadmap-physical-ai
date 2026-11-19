P4 — Missão autônoma
===================

`Índice <../../README.md>`_ • `Fase 4 <../../fases/04-simulacao-navegacao/guia.rst>`_

Problema e MVP
--------------
Dado um destino em mundo simulado, localizar, planejar, navegar, evitar obstáculos
e registrar resultado. Usar robô móvel, LiDAR/odometria, mapa gerado por SLAM,
localização AMCL ou equivalente e Nav2.

Arquitetura
-----------
Sensores → TF/SLAM ou localização → Nav2 → comandos do robô.
Supervisor envia objetivo por action e publica eventos ao backend.
Registrar mission_id, início, transições, falha, duração e resultado.
Backend indisponível não pode remover mecanismos locais de parada.

Execução
--------
* [ ] Validar sensores, TF e relógio simulado.
* [ ] Gerar/salvar mapa por SLAM e depois validar localização no mapa conhecido.
* [ ] Configurar footprint, costmaps, planner, controller e limites de velocidade.
* [ ] Implementar sucesso, falha, cancelamento e timeout no supervisor.
* [ ] Versionar mundos, poses iniciais, destinos, seeds e parâmetros.
* [ ] Definir sucesso antes da avaliação: tolerância de posição, prazo e sem colisão.
* [ ] Executar ≥20 missões, incluindo obstáculo, ruído, localização ruim e rota bloqueada.

Protocolo de avaliação
---------------------
Distribuir antecipadamente as ≥20 execuções entre casos nominais e falhas,
registrando todas as tentativas, não só sucessos. Comparar baseline de configuração
com ajustes sob os mesmos cenários e versões.
Relatar sucessos/total, duração de sucessos e falhas separadamente, colisões,
timeouts e categorias de falha. Uma parada segura por rota bloqueada pode ser
comportamento correto, mas não conta como destino alcançado.

Testar timeout, cancelamento, perda de localização e obstáculo inesperado.
Anexar logs/rosbags quando viável, sem commitar grandes arquivos, com instruções
de obtenção. Reportar limitações do simulador e variação entre execuções.

Definition of Done
------------------
* [ ] SLAM e localização demonstrados e modos documentados.
* [ ] Missões registradas de ponta a ponta e ≥20 execuções avaliadas.
* [ ] Taxa de sucesso, duração e falhas com evidências disponíveis.
* [ ] Cenários reproduzíveis e teste de parada/cancelamento.
* [ ] Vídeo compara sucesso e falha; README contém comandos e arquitetura.

Redução de escopo: mundo menor e destinos fixos; não reduzir o protocolo mínimo.
Hardware continua opcional somente após este marco estável.
