vacinasTomadas = []
acervoVacinas = ["BCG", "Hepatite B", "Pentavalente", "Poliomielite inativada", "Rotavírus humano", "Pneumocócica conjugada", "Meningocócica C", "Meningocócica ACWY", "Influenza", "Covid-19", "Febre Amarela", "Tríplice Viral", "Hepatite A", "DTP", "Varicela", "HPV", "Dengue", "Dupla Adulto"]
opcao = int(0)
while opcao != 5:
    print("--------------------------- Carteira de Vacinação ---------------------------")
    print("1 - Consultar vacinas \n2 - Adicionar Vacinas \n3 - Remover vacinas \n4 - Consultar Pendências \n5 - Finalizar a aplicação")
    opcao = int(input("Digite a opção: "))

    if opcao == 1:
      for dicionarios in vacinasTomadas:
        print(f'\n{dicionarios["codigo"]} | {dicionarios["nome"]} | ' f'{dicionarios["aplicadora"]} | {dicionarios["data"]}')
    elif opcao == 2:
      codigo = int(input("Código da vacina: "))
      nome = input("Digite o nome da vacina: ")
      aplicadora = input("Digite o nome de quem aplicou a vacina: ")
      data = input("Digite a data da aplicação no formato dd/mm/aa: ")

      vacinasTomadas.append({"codigo":codigo, "nome":nome, "aplicadora":aplicadora, "data": data})
    elif opcao == 3:
      removerCodigo = int(input("Digite o código da vacina que deseja remover: "))
      for dicionarios in vacinasTomadas:
        if dicionarios["codigo"] == removerCodigo:
          vacinasTomadas.remove(dicionarios)
    elif opcao == 4:
      pendencias = []

      for vacina in acervoVacinas:
        tomou = False
        i = 0
        while i < len(vacinasTomadas):
          if vacinasTomadas[i]["nome"] == vacina:
            tomou = True
          i += 1
        if tomou == False:
          pendencias.append(vacina)
      if len(pendencias) == 0:
        print("Não há nenhuma pendência")
      else:
        print("Vacinas pendentes: ")
        print(pendencias)
        



