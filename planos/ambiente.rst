Preparação do ambiente
======================

`Índice principal <../README.md>`_ • `Primeiras 72h <primeiras-72-horas.rst>`_

Escolhas de compatibilidade
--------------------------
* Para ML, começar com Python 3.11 se suportado pelas bibliotecas escolhidas.
  Usar uv, Poetry ou venv e registrar dependências em lockfile ou versões fixadas.
* Para robótica, base sugerida: **Ubuntu 24.04 + ROS 2 Jazzy + Gazebo Harmonic**.
  Seguir a instalação oficial e usar o Python do sistema compatível com os
  pacotes ROS (normalmente 3.12 nessa base), não forçar o venv ML 3.11 no ROS.
* Isolar ML e ROS em ambientes/processos; integrar por contratos de API/eventos
  quando houver conflitos de dependências. Fixar versões antes de avaliar.
* WSL2/VM é aceitável somente após validar GUI/RViz, aceleração, sensores,
  rede/DDS e relógio simulado; Ubuntu nativo é a referência de diagnóstico.
* GPU é opcional para os primeiros modelos; CPU e datasets pequenos bastam.
  Isaac Sim exige validação específica de hardware/driver e é opcional.
* Os links oficiais de instalação estão no `catálogo <../materiais/catalogo.rst>`_.
  Não instalar todas as stacks no primeiro dia: ML agora, robótica antes da fase 3.

Checklist da estação
--------------------
* [ ] Git e acesso ao GitHub configurados sem credenciais versionadas.
* [ ] Python e gerenciador de ambiente escolhidos; versões registradas.
* [ ] PyTorch importado; operação em tensor e treino pequeno executados.
* [ ] Docker Engine ou Desktop validado com container de exemplo.
* [ ] VS Code/PyCharm e Jupyter executando no ambiente correto.
* [ ] Para fase 3: compilador C++, CMake, colcon e ferramentas de debugging.
* [ ] Para fase 3: ROS 2 com exemplo publisher/subscriber e RViz funcionando.
* [ ] Para fase 4: Gazebo com mundo, sensores, bridge ROS e tempo simulado validados.

Evidências mínimas
------------------
No README de cada projeto, registrar SO, CPU/GPU, RAM, versões de Python,
framework, ROS/simulador quando usados e comandos reais de setup.
Validar treino, salvamento e recarga, em vez de considerar só import bem-sucedido.
Em GPU, registrar também driver/runtime e resultado equivalente em CPU quando viável.
Se falhar, capturar erro sem segredos, reduzir para exemplo oficial e corrigir
compatibilidade antes de avançar.

Organização dos repositórios
---------------------------
* [ ] Este repositório reúne índice e registros, sem datasets/pesos grandes.
* [ ] Cada projeto relevante tem repositório e link registrado no acompanhamento.
* [ ] README de projeto inclui instalação, execução, testes e avaliação.
* [ ] Pasta docs do projeto guarda decisões, diagramas e retrospectivas.
* [ ] Quadro possui Backlog, Em andamento, Validar e Concluído.
* [ ] Ignorar venv, caches, artefatos, pesos e arquivos locais de configuração
  no repositório de código antes do primeiro commit.
* [ ] Usar apenas pesos/datasets confiáveis e licenciados; não carregar
  checkpoints ou imagens Docker de origem desconhecida.
