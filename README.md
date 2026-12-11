Integrantes: Alexandre Silveira Queiroz, Allana Caren Ferreira Rodrigues, Joaquim Gomes da Silva Neto, Beatriz Araujo Faustino
Curso: Bacharelado Interdisciplinar de Ciência e Tecnologia (BICT).
Universidade Federal do Maranhão (UFMA).

# Descrição do Problema:
  Há um aplicativo chamado SUS online, um aplicativo extremamente precário, onde carece de todas as informações a respeito das vacinações. Por exemplo, na minha carteira de vacinação online consta que eu tomei somente as vacinas da covid e algumas ano passado, mas não há registro ou informação a respeito das vacinas tomadas antes da pandemia, e, por vezes, nem vacinas recentes são registradas, tal qual uma vacina de gripe que eu tomei mês passado que não consta na minha carteira digital. Inclusive a própria agente de saúde que me atendeu falou que eles não estavam aceitando carteira digital pois as informações não são atualizadas. Dito isso, apresento esse código como um protótipo de uma funcionalidade de um aplicativo já existente. 
  **Quem será beneficiado?**
  Todos serão beneficiados, pois todos possuem, ou deveriam possuir, carteira de vacinação. E a digitalização dessa carteira facilita a portabilidade aos locais como evita o extravio.
  **Como a computação pode contribuir?**
  A computação pode contribuir justamente com a digitalização da carteira de vacinação, fazendo com que fique mais ágil o processo de vacinação e tornando mais seguro o mantimento desses dados.

# Fundamentos Computacionais Utilizados: 
  Decomposição de problemas: Foi dividido o problema central, que era a gestão das vacinações do indivíduo, em problemas menores, tais como a funcionalidade de Adicionar Vacina, Remover Vacina, Consultar Vacinas e Consultar Pendências.
  Identificação de Padrões: Foi identificado padrões nas próprias aulas de Fundamentos da Computação, onde, por muitas vezes, tivemos que trabalhar com um laço de repetição while e "menus" tal qual "print("1 - opção 1 \n2 - opção 2\n3 - opção 3")". Isso fez com que não precisássemos investir muito tempo pensando em como criar um menu e em como usar um loop que somente seria interrompido quando digitássemos a opção 5.
  Abstração: Então, muitos detalhes da vacinação foram omitidos, como o local do corpo que foi aplicado, o lote, a dose e etc. Eu tentei focar apenas no essencial. Eu abstrai um procedimento do mundo real e implementei com somente as partes que julguei necessário.
  Estratégia de solução: Eu analisei o que era necessário para fazer uma espécie de carteira de vacinação online. Primeiro, é preciso poder adicionar uma nova vacinação, segundo, é necessário consultar todas as vacinações, pois senão não teria sentido fazer tudo isso. Terceiro, remover uma certa vacinação, caso algum dado tenha sido digitado errado. Quarto, eu pensei na funcionalidade de consultar vacinas pendentes depois de já ter concluído o trabalho, pois me veio a mente que poderia ser uma funcionalidade útil.
  A princípio foi utilizado uma lista de variáveis normais para guardar a vacinação. Da seguinte forma: era guardado o código da vacina, depois o nome, quem aplicou e, por fim, a data. Isso tudo em uma lista, e já que era organizada dessa forma, eu sabia que o índice 0 da lista seria um código, o índice 1 seria o nome, índice 2 seria quem aplicou, o índice 3 seria a data, o índice 4 começaria uma nova vacinação. Então as vacinações teriam 4 casas como intervalo, se uma começa no índice 21, então a próxima começa no índice 25. Nos lembramos que no javascript tem como fazer um array de objetos, o que me lembrou que era possível fazer uma lista de dicionários, e que isso facilitaria tanto a escrita do código quanto a legibilidade, e foi por esse caminho que eu optei ir. O resto do código não há nada de novo, apenas um loop while, algumas condicionais, e laços de repetição para percorrer a lista de dicionários para realizar uma comparação.

# Solução Proposta:
  A solução proposta é justamente a funcionalidade de adicionar, remover, consultar vacinas tomadas e consultar vacinas pendentes. Isso seria usado pelas agentes de saúde na hora da vacinação, até porque é crime o cidadão comum editar sua carteirinha de vacinação por conta própria.
  
