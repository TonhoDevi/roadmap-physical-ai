Fase 3 — C++ direcionado e ROS 2
==============================

`Índice principal <../../README.md>`_ • Dias 61–90 •
`Projeto 3 <../../projetos/03-robo-telemetrado/plano.rst>`_

Objetivo e entrada
------------------
Criar e depurar um grafo ROS 2 e integrar telemetria ao backend.
Entrada: integração e contratos de dados praticados no P2.
Usar a combinação validada no `plano de ambiente <../../planos/ambiente.rst>`_.

Revisão sob demanda
------------------
* **Referências, ponteiros e memória:** entender ownership e tempo de vida;
  evitar acesso a objetos destruídos em callbacks.
* **RAII e smart pointers:** recursos acompanham a vida do objeto;
  preferir ownership explícito e evitar ciclos de shared pointers.
* **Classes, STL e CMake:** ler interfaces, containers e alvos de build
  suficientes para implementar um nó; não fazer meses de C++ genérico.
* **Debugging:** localizar erro por stack trace, logs, inspeção de mensagens
  e redução do grafo antes de alterar vários componentes.

Tutorial de execução
--------------------
* [ ] Instalar ROS 2; configurar ambiente e criar workspace com colcon.
* [ ] Criar packages e um publisher/subscriber; incluir ao menos um nó C++.
* [ ] Implementar service/client e action com cancelamento.
* [ ] Usar parameters e launch files para execução repetível.
* [ ] Inspecionar nós, tópicos, tipos, frequência e conexões; visualizar no RViz.
* [ ] Adicionar testes, timestamps, identificador de execução e logs estruturados.
* [ ] Conectar gateway de telemetria ao backend e entregar P3.

Resumos ROS 2
-------------
* **Nós/packages/workspace:** unidade de execução, distribuição e conjunto de build.
* **Tópicos:** fluxo assíncrono contínuo; QoS determina confiabilidade,
  histórico e compatibilidade entre endpoints.
* **Serviços:** pedido/resposta curto; não bloquear com uma missão longa.
* **Actions:** tarefas longas com feedback, resultado e cancelamento.
* **Parameters/launch:** configuração de nós e inicialização coordenada.
* **Tempo:** usar relógio de simulação consistentemente; misturar tempo de
  parede com simulado quebra correlação e transforms.
* **Gateway:** traduz mensagens e desacopla ROS 2 do contrato HTTP/eventos.
  Uma falha do backend não deve bloquear callbacks de controle.

Materiais e saída
-----------------
Usar `ROS 2 oficial e Robotics Software Engineer <../../materiais/catalogo.rst>`_.
Conteúdo ROS 1 é conceitual, não receita de instalação de ROS 2.

* [ ] Crio packages e explico nós/tópicos/serviços/actions.
* [ ] Depuro o grafo sem copiar um projeto pronto.
* [ ] P3 registra telemetria e recupera desconexões de forma limitada e testada.

Se travar, usar uma interface de consulta simples no lugar de dashboard.
Próxima: `Fase 4 <../04-simulacao-navegacao/guia.rst>`_.
