from deep_translator import MyMemoryTranslator

while True:
    print("\n=== TRADUTOR INGLÊS <-> PORTUGUÊS (BR) ===")
    print("1 - Inglês para Português (Brasil)")
    print("2 - Português (Brasil) para Inglês")
    print("3 - Sair")

    opcao = input("Escolha uma opção: ").strip()

    if opcao == "1":
        texto = input("Digite o texto em Inglês: ").strip()
        if texto:
            try:
                traducao = MyMemoryTranslator(source="en-US", target="pt-BR").translate(texto)
                print(f"Tradução (PT-BR): {traducao}")
            except Exception as erro:
                print(f"Não foi possível traduzir agora. Tente novamente. ({erro})")
        else:
            print("Nenhum texto foi digitado.")

    elif opcao == "2":
        texto = input("Digite o texto em Português: ").strip()
        if texto:
            try:
                traducao = MyMemoryTranslator(source="pt-BR", target="en-US").translate(texto)
                print(f"Tradução (Inglês): {traducao}")
            except Exception as erro:
                print(f"Não foi possível traduzir agora. Tente novamente. ({erro})")
        else:
            print("Nenhum texto foi digitado.")

    elif opcao == "3":
        print("Encerrando o tradutor. Até logo!")
        break

    else:
        print("Opção inválida. Digite 1, 2 ou 3.")
