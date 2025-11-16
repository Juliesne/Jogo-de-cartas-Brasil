import random

def gerar_atributos():
    return {
        "populacao":random.randint( 50_000, 1_000_000),
        "pib":random.randint( 200_000, 8_000_000),
        "postos_turisticos":random.randint( 1, 20),
        "area":random.randint( 2_000, 50_000),
    }

# Listas e dicionário
norte = ["Amazonas", "Acre", "Roraima", "Pará", "Tocantins", "Rondonia"]
nordeste = ["Maranhão", "Ceará", "Rio Grande do Norte", "Paraíba", "Pernambuco", "Alagoas", "Sergipe", "Bahia", "Piauí"]
centro_oeste = ["Mato Grosso", "Mato Grosso do Sul", "Distrito Federal"]
sudeste = ["Minas Gerais", "Espirito Santo", "Rio de Janeiro", "São Paulo"]
sul = ["Paraná", "Santa Catarina", "Rio Grande do Sul"]

zonas = {
    1: norte,
    2: nordeste,
    3: centro_oeste,
    4: sudeste,
    5: sul,
}

print("---- Bem vindo ao Jogo de Cartas ----")

# Menu principal
while True:
    print("\nMenu principal do jogo")
    print("1 - Começar o Jogo")
    print("2 - Regras")
    print("3 - Sobre")
    print("4 - Sair")

    opcao = input("Selecione uma opção: ")

    if opcao == "1":

        print("\nPronto para Jogar!")
        print("Agora escolha uma zona do Brasil:")

        print("1 - Norte")
        print("2 - Nordeste")
        print("3 - Centro-Oeste")
        print("4 - Sudeste")
        print("5 - Sul")

        zona_escolhida = int(input("Digite o número da zona: "))
        print("\nZona escolhida:", zona_escolhida)

        estados_disponiveis = zonas[zona_escolhida]

        print("\nVocê pode escolher 3 estados.")
        print("Estados da zona:")

        # Mostrar lista numerada
        for i, estado in enumerate(estados_disponiveis, start=1):
            print(f"{i} - {estado}")

        escolhas_jogador = []

        for i in range(3):
            escolha = input(f"\nEscolha o estado {i + 1} (nome ou número): ").strip()

            while True:
                # Escolheu por número
                if escolha.isdigit():
                    num = int(escolha)
                    if 1 <= num <= len(estados_disponiveis):
                        estado_escolhido = estados_disponiveis[num - 1]
                        break
                    else:
                        print("Número inválido!")

                # Escolheu por nome
                elif escolha in estados_disponiveis:
                    estado_escolhido = escolha
                    break

                # Repetição caso inválido
                print("Estado inválido! Digite um nome ou número válido.")
                escolha = input("Escolha novamente: ").strip()

            escolhas_jogador.append(estado_escolhido)

        print("\nEstados escolhidos pelo jogador:", escolhas_jogador)
        cartas_jogador={}

        for estado in escolhas_jogador:
            cartas_jogador[estado] = gerar_atributos()
            print("Cartas do jogador :")
        for estado,atributos in cartas_jogador.items():
            print(f"\n{estado}")
            for nome, valor in atributos.items():
                print(f"{nome} - {valor}")

#Criar a carta da máquina
        zona_pc = random.choice(list(zonas.keys()))
        estado_pc = random.choice(zonas[zona_pc])

        carta_pc = gerar_atributos()

        print("\nCarta da máquina:")
        print("Estado:", estado_pc)
        for nome, valor in carta_pc.items():
            print(f"{nome} - {valor}")

#Comparar atributos
        atributos_escolhido = random.choice(["populacao", "pib", "pontos_turisticos","area"])
        print("\n Atributo escolhido para a batalha:", atributos_escolhido)

        valor_jogador = cartas_jogador[escolhas_jogador[0]][atributos_escolhido]
        valor_pc = carta_pc [atributos_escolhido]

        print("Voce :",valor_jogador)
        print("Máquina :", valor_pc)

        if valor_jogador > valor_pc:
            print("Voce venceu!")
        elif valor_jogador < valor_pc:
            print("Maquina venceu!")
        else:
            print("Empate!")

    elif opcao == "2":
        print("\nRegras do jogo:")
        print("Você escolhe uma zona e depois 3 estados dela.")
        print("Cada estado ganha atributos aleatórios.")
        print("Você disputa com a máquina em 4 atributos:")
        print("População, PIB, Pontos turísticos e Área.")
        print("Quem ganhar mais atributos vence a rodada!")

    elif opcao == "3":
        print("\nSobre o jogo:")
        print("Jogo educativo baseado em zonas e estados brasileiros.")
        print("Atribuições aleatórias criam batalhas estilo 'Super Trunfo'.")

    elif opcao == "4":
        print("Saindo do jogo...")
        break

    else:
        print("Opção inválida! Tente novamente.")
