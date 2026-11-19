Fase 2 — Visão computacional e percepção
======================================

`Índice principal <../../README.md>`_ • Dias 31–60 •
`Projeto 2 <../../projetos/02-percepcao-visual/plano.rst>`_

Objetivo e entrada
------------------
Converter imagem/vídeo em informação útil para outro sistema.
Entrada: treino, inferência e avaliação do P1 compreendidos.

Ordem de execução e resumos
--------------------------
* [ ] **OpenCV:** leitura, BGR/RGB, resize, filtros, contornos e captura de vídeo.
  Conferir resolução, canais e tempo por frame antes de culpar o modelo.
* [ ] **CNNs e transfer learning:** convoluções aprendem padrões espaciais;
  reutilizar pesos e ajustar camadas reduz custo e necessidade de dados.
* [ ] **Detecção:** YOLO ou equivalente produz classe, bounding box e confiança.
  Confiança não é garantia de acerto; calibrar limiar com validação.
* [ ] **Segmentação:** máscara por pixel; IoU mede interseção/união e Dice
  mede sobreposição. Implementar apenas se o problema exigir contornos precisos.
* [ ] **Profundidade e calibração:** pixels não são metros. Intrínsecos,
  extrínsecos, distorção e frames importam para posicionamento.
* [ ] **Feature matching e localização visual:** correspondências entre imagens
  estimam movimento sob hipóteses; textura pobre e objetos móveis geram falhas.
* [ ] **Introdução a SLAM:** estimar trajetória e mapa conjuntamente;
  estudar o conceito aqui e implementar navegação na fase 4.
* [ ] Implementar P2 com eventos, avaliação em dados separados e análise de erros.

Métricas
--------
Precision penaliza falsos positivos; recall evidencia alvos perdidos.
AP resume a curva precision–recall; mAP agrega classes e depende dos limiares
de IoU. Sempre registrar a variante usada, por exemplo mAP@0.5 e mAP@0.5:0.95.
Latência e FPS não são intercambiáveis em pipelines com filas e batching.
Separar vídeos por sequência/cena para evitar frames quase idênticos nos splits.

Materiais
---------
`Computer Vision, OpenCV e aprofundamento opcional <../../materiais/catalogo.rst>`_.
Consultar a documentação da implementação escolhida e a licença de código,
pesos e dataset antes de publicar ou distribuir.

Critério de saída
-----------------
* [ ] Escolho e explico métricas adequadas.
* [ ] Mostro falsos positivos, falsos negativos e limitações.
* [ ] P2 integra percepção com outro componente e documenta precisão e latência.

Se travar, usar vídeo gravado e uma classe; câmera ao vivo e segmentação são
extensões. Próxima: `Fase 3 <../03-cpp-ros2/guia.rst>`_.
