# Guia prático acelerado de Physical AI

**Backend → AI → Robotics → Physical AI**

Execução em 6 meses, com aprofundamento até 12 meses. Referência inicial: novembro de 2026.

Este repositório é o centro de estudos, decisões e evidências da jornada.
Parte de experiência com Java/Spring, sistemas distribuídos, Python,
mecatrônica, cálculo, álgebra linear e robótica/OBR, com inglês B2.2 e
TQ Physical AI concluído. Não é uma formação genérica começando do zero.

**Regra principal:** vídeo gera contexto; código executando gera habilidade;
projeto reproduzível gera portfólio.

## Sumário

- [Como usar](#como-usar)
- [Estrutura e navegação](#estrutura-e-navegação)
- [Fases e marcos](#fases-e-marcos)
- [Projetos](#projetos)
- [Começar agora](#começar-agora)
- [Rotina e acompanhamento](#rotina-e-acompanhamento)
- [Materiais e resumos](materiais/catalogo.rst)
- [Hardware, cloud e segurança](#hardware-cloud-e-segurança)
- [Portfólio e revisão de 6–12 meses](#portfólio-e-revisão-de-612-meses)

## Como usar

1. Comece pelo [plano das próximas 72 horas](planos/primeiras-72-horas.rst)
   e pela [preparação do ambiente](planos/ambiente.rst).
2. Escolha **uma fase principal por vez**. Abra o guia da fase na tabela abaixo,
   consulte os resumos e escolha somente o material necessário à próxima entrega.
3. Crie uma issue usando o [modelo de execução](acompanhamento/modelos.rst).
   Use as colunas **Backlog → Em andamento → Validar → Concluído**.
4. Estude, implemente e valide no mesmo ciclo. Mantenha os experimentos e
   o código em um repositório próprio para cada projeto relevante; registre
   aqui seus links, decisões e resultados.
5. Marque os checklists conforme produzir evidências. Nas páginas `.rst`,
   troque `[ ]` por `[x]` ao editar; são checklists textuais, não botões.
6. Avance pelo **critério de saída**, não por dias decorridos ou certificado.
   Se terminar antes, avance. Se travar, reduza escopo, sem retirar segurança,
   testes ou avaliação.
7. Faça uma retrospectiva de 20 minutos a cada 14 dias.

Os dias são janelas de referência, contadas a partir do início real.
Nenhum resultado está marcado como concluído antecipadamente. Este repositório
contém planos, não implementações ou certificados de domínio.

## Estrutura e navegação

```text
README.md                   índice e instruções de uso
fases/                      seis etapas, com resumos dos assuntos
projetos/                   cinco planos de execução e Definition of Done
planos/                     ambiente, primeiras 72h, rotina e meses 7–12
materiais/                  resumos dos cursos e referências oficiais
acompanhamento/              modelos de issue, métricas, decisões e retrospectiva
```

As páginas auxiliares usam reStructuredText (`.rst`), renderizado pelo GitHub,
e links relativos. Não há aplicação para instalar ou suite de testes neste
repositório documental. Comandos de treino, APIs, testes e demos pertencem aos
repositórios dos projetos e devem constar nos respectivos READMEs.

## Fases e marcos

| Fase | Janela | Resultado verificável |
| --- | --- | --- |
| [1 — PyTorch e Deep Learning](fases/01-deep-learning/guia.rst) | Dias 1–30 | Ambiente, treino reproduzível e serviço de inferência |
| [2 — Visão e percepção](fases/02-visao-computacional/guia.rst) | Dias 31–60 | Modelo avaliado em vídeo e integrado por API/eventos |
| [3 — C++ e ROS 2](fases/03-cpp-ros2/guia.rst) | Dias 61–90 | Nós, tópicos, serviços, actions e telemetria em simulação |
| [4 — Simulação e navegação](fases/04-simulacao-navegacao/guia.rst) | Dias 91–120 | Percepção, localização e planejamento; ≥20 missões medidas |
| [5 — Physical AI e RL sob demanda](fases/05-physical-ai/guia.rst) | Dias 121–180 | Capstone perceber–planejar–agir–verificar; ≥30 cenários |
| [6 — Portfólio e especialização](fases/06-portfolio/guia.rst) | Meses 7–12 | Projeto refinado, decisão de especialização e hardware |

O marco de 180 dias é um sistema sério **em simulação**, reproduzível e
explicável. Não é promessa de domínio completo nem de contratação.

## Projetos

| Plano | Entrega central | Evidência mínima |
| --- | --- | --- |
| [P1 — Serviço de inferência](projetos/01-servico-inferencia/plano.rst) | PyTorch + FastAPI + cliente Spring + Docker | Baseline, testes e latência p50/p95 |
| [P2 — Percepção visual](projetos/02-percepcao-visual/plano.rst) | Detecção em vídeo e eventos | Precision/recall/mAP, latência e erros conhecidos |
| [P3 — Robô telemetrado](projetos/03-robo-telemetrado/plano.rst) | ROS 2 → gateway → backend | Pose, velocidade, estado e tratamento de desconexão |
| [P4 — Missão autônoma](projetos/04-missao-autonoma/plano.rst) | SLAM/localização + Nav2 + registro de missão | ≥20 execuções, falhas e duração |
| [P5 — Agente de coleta](projetos/05-capstone/plano.rst) | Objetivo → percepção → ação → feedback | ≥30 cenários e segurança testada |

P1–P4 são os quatro projetos-base. P5 é a integração final e pode reutilizar
componentes com versões fixadas e atribuição, sem duplicar tudo. Ao final,
selecione **quatro destaques de portfólio**, incluindo o capstone; não é necessário
destacar todos os exercícios.

## Começar agora

- [ ] Escolher Deep Learning como trilha principal.
- [ ] Validar Python/PyTorch, Docker e Jupyter com a stack compatível.
- [ ] Treinar, validar, salvar e recarregar um modelo pequeno.
- [ ] Abrir issue do P1 com escopo, métricas e Definition of Done.
- [ ] Reservar dois blocos de estudo e um de implementação.
- [ ] Registrar o início real e o link do repositório do P1.

Siga o [passo a passo de 72 horas](planos/primeiras-72-horas.rst).
Não espere terminar o curso para iniciar o projeto.

## Rotina e acompanhamento

Use o [plano semanal](planos/rotina-semanal.rst) e os
[modelos de acompanhamento](acompanhamento/modelos.rst).
O alvo é **8–12 horas por semana**, com implementação como maior bloco.
Na semana de energia alta, aumente código e experimentos, não cursos simultâneos.

Para cada entrega, registre: commit, ambiente, dataset/licença, configuração,
seed, comandos, métricas, limitações e próxima tarefa. Vídeos sozinhos não
substituem evidência reproduzível.

## Hardware, cloud e segurança

- **Até o marco de 120 dias: não comprar hardware.** Use simulação e webcam existente.
- Após navegação estável, considere RGB-D ou kit móvel somente com hipótese,
  projeto, compatibilidade, orçamento, riscos e critério de sucesso definidos.
- Após o capstone, avalie Raspberry Pi para integração leve ou Jetson para
  edge AI; verifique suporte da stack e custo total antes de escolher.
- Braço robótico somente após frames, planejamento e segurança em simulação.
  Sucesso simulado não autoriza execução física sem nova avaliação de risco.
- Azure/cloud é apoio opcional: CI/CD, imagens, telemetria, armazenamento ou
  inferência, apenas quando resolver uma necessidade medida.
- Não versione credenciais, dados internos, vídeos identificáveis sem permissão
  ou materiais de cursos restritos. Use dados públicos licenciados e resumos próprios.
- APIs e ROS 2 devem ficar em ambiente local/rede isolada durante o estudo.
  Não exponha controle do robô à internet. Limites, timeout, parada e estado seguro
  são requisitos desde a simulação.

## Portfólio e revisão de 6–12 meses

Cada projeto deve ter README principal em inglês (resumo em português opcional),
arquitetura, instalação, execução, testes, métricas, limitações e demo de 2–4 minutos.
Grave também uma explicação técnica de aproximadamente 2 minutos em inglês.
Leia um paper ou technical report por mês, resumindo método, métricas e limitações.

Publique resultados com problema, decisão, evidência e limitação. Destaque no
currículo a integração backend–IA–robótica. Explore comunidades e oportunidades
de AI Engineering, Computer Vision e sistemas autônomos trimestralmente,
sem decisões profissionais impulsivas.

Use a [fase 6](fases/06-portfolio/guia.rst) e o
[plano de revisão e aprofundamento](planos/revisao-6-12-meses.rst) para decidir
entre robótica móvel, manipulação, percepção, pesquisa aplicada ou hardware.