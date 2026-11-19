Fase 4 — Simulação, localização e planejamento
============================================

`Índice principal <../../README.md>`_ • Dias 91–120 •
`Projeto 4 <../../projetos/04-missao-autonoma/plano.rst>`_

Objetivo e entrada
------------------
Executar uma missão autônoma em simulação com resultado observável.
Entrada: grafo ROS 2, telemetria e tempo simulado dominados no P3.

Execução e resumos
------------------
* [ ] **Simulação:** usar robô móvel e mundo existentes no Gazebo.
  Isaac Sim é alternativa, não uma segunda stack obrigatória.
* [ ] **LiDAR e odometria:** distância a obstáculos e estimativa incremental
  de movimento; ruído e deriva precisam aparecer na avaliação.
* [ ] **TF:** manter árvore coerente map → odom → base_link → sensores;
  transform exige frame e timestamp corretos, sem publicadores conflitantes.
* [ ] **SLAM:** construir mapa e estimar pose; salvar mapa e configuração.
* [ ] **AMCL:** estimar pose probabilística em mapa conhecido. Mapear e
  localizar são modos distintos; não iniciar ambos sem entender o setup.
* [ ] **Nav2:** planner define caminho, controller gera comandos locais,
  costmaps representam ocupação/custos e behaviors tratam recuperações.
* [ ] Enviar destinos por action, acompanhar feedback, cancelar e registrar resultado.
* [ ] Testar obstáculos, sensor ruidoso, localização degradada e rota bloqueada.
* [ ] Executar P4 pelo menos 20 vezes com cenários e configurações versionados.

Materiais
---------
`Nav2, ROS 2, Gazebo e Isaac Sim <../../materiais/catalogo.rst>`_.
Começar pelos exemplos da distribuição escolhida; não misturar tutoriais de
Gazebo Classic com Gazebo moderno.

Critério de saída
-----------------
* [ ] Robô localiza-se, planeja, navega e publica resultado da missão.
* [ ] ≥20 execuções reproduzíveis com taxa de sucesso, duração e falhas categorizadas.
* [ ] Demo compara sucesso e falha; backend registra início, eventos e término.
* [ ] Timeout, cancelamento e parada impedem missão indefinida.

Se travar, usar mundo pequeno e mapa previamente gerado, mantendo evidência
separada da etapa de SLAM. Não comprar hardware para contornar falha de software.
Próxima: `Fase 5 <../05-physical-ai/guia.rst>`_.
