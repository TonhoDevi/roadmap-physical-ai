P2 — Percepção visual
=====================

`Índice <../../README.md>`_ • `Fase 2 <../../fases/02-visao-computacional/guia.rst>`_

Problema e MVP
--------------
Detectar objetos relevantes em vídeo e produzir eventos utilizáveis por outro
componente. Começar com arquivo gravado, poucas classes e detector pré-treinado
licenciado. Segmentação, profundidade e câmera ao vivo são extensões.

Arquitetura
-----------
Vídeo → OpenCV → detector → bounding boxes/confiança → produtor Python →
API/eventos → serviço Spring para histórico ou alertas.
Evento inclui id, timestamp, frame, classe, confiança, box e versão do modelo.
Definir coordenadas e resolução; não confundir pixels com posição 3D.

Execução
--------
* [ ] Selecionar vídeos públicos autorizados, documentar licença e anotações.
* [ ] Separar treino/validação/teste por cena ou sequência, sem frames vizinhos entre splits.
* [ ] Medir detector base; ajustar limiar em validação e congelar para teste.
* [ ] Produzir vídeo anotado e eventos com schema validado.
* [ ] Integrar consumidor Spring e limitar filas/retries para evitar backlog ilimitado.
* [ ] Avaliar qualidade e latência; catalogar erros por iluminação, oclusão e classe.

Validação
---------
Testar frame vazio/corrompido, ausência de objeto, múltiplos alvos, box inválida,
duplicação de evento e consumidor indisponível. Usar vídeo pequeno licenciado
como fixture e validar contrato sem depender sempre de GPU.
Reportar precision, recall e mAP com limiares/variante explícitos, por classe
quando possível. Medir p50/p95 desde captura/leitura até evento consumido,
informando política de descarte, FPS, hardware e tamanho da amostra.
Definir meta após baseline e antes de mudanças; não escolher só cenas favoráveis.

Definition of Done
------------------
* [ ] Dataset, pesos, código e licenças documentados.
* [ ] Baseline/final e falsos positivos/negativos demonstrados.
* [ ] Eventos integram outro componente com tratamento de falha.
* [ ] Testes e comandos de execução publicados; Docker quando viável.
* [ ] Se Docker não for viável, motivo e ambiente alternativo reproduzível registrados.
* [ ] Vídeo de 2–4 minutos, arquitetura e limitações publicados.

Redução de escopo: uma classe e vídeo offline, mantendo avaliação e integração.
Saída: escolher métricas e explicar erros e impacto no consumidor.
