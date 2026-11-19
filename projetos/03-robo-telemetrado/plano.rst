P3 — Robô telemetrado
=====================

`Índice <../../README.md>`_ • `Fase 3 <../../fases/03-cpp-ros2/guia.rst>`_

Problema e MVP
--------------
Observar pose, velocidade e estado de um robô simulado a partir do backend.
Usar modelo existente no Gazebo, ao menos um nó C++ e um gateway Python/C++.
Dashboard completo é opcional; consulta de histórico ou alerta simples basta.

Arquitetura
-----------
Simulador → tópicos ROS 2 → gateway com buffer limitado → API backend →
histórico/alertas. Separar caminho de telemetria do caminho de controle.
Mensagem inclui robot_id, run_id, sequência, timestamp, frame, unidades e estado.

Execução
--------
* [ ] Criar workspace, packages, launch e configuração versionados.
* [ ] Publicar/subscrever pose, velocidade e estado; documentar QoS.
* [ ] Demonstrar service/client e action cancelável, mesmo que em exemplo pequeno.
* [ ] Usar parameters e RViz para inspeção.
* [ ] Implementar gateway com timeout, retry limitado e política de descarte.
* [ ] Persistir amostras e consultar histórico ou emitir alerta.
* [ ] Correlacionar logs com run_id e documentar relógio de simulação.

Validação e métricas
-------------------
Testar serialização, unidades, mensagem inválida, timestamps fora de ordem,
backend desligado, retorno da conexão e buffer cheio.
Reiniciar simulador para verificar tratamento de salto no tempo.
Medir frequência produzida/recebida, perda/duplicação e atraso com relógios
comparáveis; não subtrair tempo de parede de tempo simulado.
Registrar baseline nominal e resultado sob desconexão com duração/carga definidas.

Definition of Done
------------------
* [ ] Launch reproduz o grafo e README explica tópicos, serviços e actions.
* [ ] Pose, velocidade e estado chegam ao backend com frames/unidades corretos.
* [ ] Desconexão não bloqueia controle nem cresce memória indefinidamente.
* [ ] Testes de nó/gateway/contrato e evidências de recuperação registrados.
* [ ] Demo mostra RViz, histórico/alerta e uma falha de conexão.
* [ ] Ambiente isolado, sem portas de controle expostas à internet.

Redução de escopo: histórico via API e robô simples, sem interface gráfica própria.
Saída: criar packages e depurar grafo de forma independente.
