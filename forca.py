import random

def menu_principal():
    while True:
        print("\n" + "="*40)
        print("       🎮 BEM-VINDO AO MENU DE JOGOS 🎮")
        print("="*40)
        print("1 - Jogo da Adivinhação (Adivinhe o número)")
        print("2 - Jogo da Forca")
        print("3 - Sair")
        print("="*40)
        
        opcao = input("\nEscolha uma opção (1, 2 ou 3): ").strip()
        
        if opcao == "1":
            jogo_adivinhacao()
        elif opcao == "2":
            jogo_forca()
        elif opcao == "3":
            print("\nObrigado por jogar! Até a próxima! 👋")
            break
        else:
            print("Opção inválida! Digite 1, 2 ou 3.")


def jogo_adivinhacao():
    print("\n" + "-"*40)
    print("       🎲 JOGO DA ADIVINHAÇÃO 🎲")
    print("-"*40)
    
    numero_secreto = random.randint(1, 100)
    tentativas = 0
    max_tentativas = 10
    
    print("Adivinhe o número entre 1 e 100!")
    print(f"Você tem {max_tentativas} tentativas.\n")
    
    while tentativas < max_tentativas:
        try:
            chute = int(input("Digite seu palpite: "))
            tentativas += 1
            
            if chute < numero_secreto:
                print("Mais alto! ⬆️")
            elif chute > numero_secreto:
                print("Mais baixo! ⬇️")
            else:
                print(f"\n🎉 PARABÉNS! Você acertou o número {numero_secreto} em {tentativas} tentativas!")
                break
                
            print(f"Tentativas restantes: {max_tentativas - tentativas}")
            
        except ValueError:
            print("Por favor, digite apenas números!")
            continue
    
    else:
        print(f"\n😢 Você não conseguiu acertar. O número era {numero_secreto}.")
    
    input("\nPressione ENTER para voltar ao menu...")


def jogo_forca():
    print("\n" + "-"*40)
    print("       🪢 JOGO DA FORCA 🪢")
    print("-"*40)
    
    # ===================== ESCOLHA DO TEMA =====================
    print("\nEscolha o tema:")
    print("1 - Animais")
    print("2 - Comidas")
    print("3 - Países")
    
    tema = input("\nDigite 1, 2 ou 3: ").strip()
    
    if tema == "1":
        arquivo = "animais.txt"
    elif tema == "2":
        arquivo = "comidas.txt"
    elif tema == "3":
        arquivo = "paises.txt"
    else:
        print("Tema inválido! Usando Animais por padrão.")
        arquivo = "animais.txt"
    
    # ===================== LER PALAVRAS =====================
    try:
        with open(arquivo, "r", encoding="utf-8") as f:
            palavras = f.readlines()
    except FileNotFoundError:
        print(f"Erro: Arquivo '{arquivo}' não encontrado!")
        print("Certifique-se de que os arquivos existem no mesmo diretório.")
        input("\nPressione ENTER para voltar ao menu...")
        return
    
    palavras = [p.strip().upper() for p in palavras if p.strip()]
    
    if not palavras:
        print("Erro: O arquivo não contém palavras!")
        input("\nPressione ENTER para voltar ao menu...")
        return
    
    palavra_secreta = random.choice(palavras)
    
    # ===================== PREPARAÇÃO =====================
    letras_acertadas = ["_" for _ in palavra_secreta]
    erros = 0
    max_erros = 6
    
    print(f"\nA palavra tem {len(palavra_secreta)} letras. Boa sorte!\n")
    
    while erros < max_erros:
        # Mostrar palavra atual
        print("Palavra: ", " ".join(letras_acertadas), end="")
        print(f"   Erros: {erros}/{max_erros}")
        
        chute = input("\nDigite uma letra: ").strip().upper()
        
        if len(chute) != 1 or not chute.isalpha():
            print("Por favor, digite apenas uma letra!")
            continue
        
        # Verificar se a letra já foi chutada
        if chute in letras_acertadas:
            print("Você já tentou essa letra!")
            continue
        
        # Verificar acerto
        acertou_alguma = False
        for i in range(len(palavra_secreta)):
            if chute == palavra_secreta[i]:
                letras_acertadas[i] = chute
                acertou_alguma = True
        
        if not acertou_alguma:
            erros += 1
            print("Letra errada! 😢")
        else:
            print("Boa! Letra correta! ✅")
        
        # Verificar vitória
        if "_" not in letras_acertadas:
            print("\n" + "="*40)
            print("🎉 PARABÉNS! Você acertou a palavra!")
            print(f"A palavra era: {palavra_secreta}")
            print("="*40)
            break
    
    else:
        # Perdeu
        print("\n" + "="*40)
        print("😭 Você foi enforcado!")
        print(f"A palavra era: {palavra_secreta}")
        print("="*40)
    
    input("\nPressione ENTER para voltar ao menu...")


# ===================== INICIAR O PROGRAMA =====================
if __name__ == "__main__":
    menu_principal()