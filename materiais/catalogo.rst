Catálogo de materiais e resumos
==============================

`Índice principal <../README.md>`_

Use uma fonte principal por fase e referências sob demanda. Estes são resumos
de escopo, não reprodução de aulas nem declaração de cursos concluídos.
Oferta, conteúdo e acesso podem mudar; confira a ementa antes de pagar.

Formações
---------
* **TQ at Accenture — Agentic Thinking 101, Building Apps with AI e shorts:**
  contexto de aplicações com IA, ferramentas, MCP e riscos de prompt injection.
  Saída: breve nota sobre quando usar agentes e quais entradas são não confiáveis.
  Acesso pelo portal corporativo autorizado; não há URL pública confirmada.
  Se indisponível, continuar PyTorch, sem bloquear a fase.
* **TQ Physical AI:** marco inicial já concluído, não próxima tarefa.
  Relaciona IA a sistemas que percebem e atuam no mundo. Registrar aprendizados
  em palavras próprias; certificado/material interno não deve ser publicado.
* **Deep Learning Nanodegree:** trilha principal para redes, PyTorch e CNNs;
  Transformers e modelos generativos entram depois do pipeline básico.
  Evidência: treino/validação e P1, não apenas certificado.
  `Página do curso <https://www.udacity.com/course/deep-learning--nd101>`_.
* **Computer Vision Nanodegree:** percepção, detecção e fundamentos de localização.
  Usar na fase 2 e retomar localização na fase 4. Evidência: análise de erros do P2.
  `Página do curso <https://www.udacity.com/course/computer-vision-nanodegree--nd891>`_.
* **Robotics Software Engineer:** conceitos de C++, ROS, sensores, Gazebo,
  localização e planejamento. Pode conter ROS 1/Gazebo Classic: aproveitar
  conceitos, mas portar implementação com documentação ROS 2 atual.
  `Página do curso <https://www.udacity.com/course/robotics-software-engineer--nd209>`_.
* **Advanced Computer Vision and Deep Learning:** aprofundamento opcional após P2.
  O esboço não identifica provedor/edição; confirmar ementa e endereço antes
  de escolher. Não pressupor um curso específico nem bloquear a trilha.

Referências oficiais
--------------------
* **PyTorch Tutorials:** tensores, autograd, treino, avaliação, checkpoints e
  transfer learning. Começar por Learn the Basics; reproduzir sem copiar.
  `Tutoriais <https://docs.pytorch.org/tutorials/index.html>`_.
* **NumPy:** arrays, shapes, broadcasting e álgebra matricial; revisar somente
  operações necessárias ao pipeline.
  `Guia <https://numpy.org/doc/stable/user/>`_.
* **OpenCV:** processamento de imagens, vídeo, calibração e features.
  Conferir convenções de canais e coordenadas com exemplos pequenos.
  `Documentação <https://docs.opencv.org/4.x/>`_.
* **ROS 2 Jazzy:** instalação, nós, tópicos, services, actions, QoS, launch e testes.
  Referência de API e execução para as fases 3–4.
  `Documentação <https://docs.ros.org/en/jazzy/>`_.
* **Gazebo Harmonic:** mundos, modelos, sensores, física e integração ROS.
  Base sugerida de simulação com ROS 2 Jazzy; evitar instruções de Gazebo Classic.
  `Documentação <https://gazebosim.org/docs/harmonic/>`_.
* **Nav2:** navegação ROS 2, configuração de costmaps, planners, controllers
  e recuperação. Usar instruções compatíveis com a distribuição selecionada.
  `Documentação <https://docs.nav2.org/>`_.
* **NVIDIA Isaac Sim:** simulação, sensores e workflows de robótica/Physical AI.
  Alternativa após verificar GPU, VRAM, drivers, sistema e versão do ROS bridge;
  não presumir funcionamento em notebook ou WSL2.
  `Documentação e requisitos <https://docs.isaacsim.omniverse.nvidia.com/latest/>`_.
* **Gymnasium:** contrato de ambientes RL, observações, ações, reset/step,
  terminação e truncamento. Útil apenas se o experimento justificar RL.
  `Documentação <https://gymnasium.farama.org/>`_.
* **Stable-Baselines3:** algoritmos RL de referência e recomendações de avaliação;
  facilita baseline, mas não substitui desenhar recompensa e protocolo.
  `Documentação <https://stable-baselines3.readthedocs.io/en/master/>`_.

Como resumir cada material consumido
-----------------------------------
Usar o `modelo de resumo <../acompanhamento/modelos.rst>`_: referência e seção,
conceito em palavras próprias, exemplo executado, aplicação no projeto,
limitações e próxima experiência. Resumos dos assuntos estão em cada fase.
Para papers mensais, acrescentar hipótese, método, dataset, métricas,
baseline, limitações e o que seria necessário para reproduzir.
