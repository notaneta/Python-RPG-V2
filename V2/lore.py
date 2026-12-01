import time
from util import limpar_tela

def dialogo(texto):

    for letra in texto:

        print(letra, end="", flush=True)

        if letra in [".", "!", "?"]:
            time.sleep(0.3)     # Pausa automatica nos pontos.
        else:
            time.sleep(0.03)

    print()

def historia_bosses_f(heroi, boss):
    historia = historia_bosses.get(boss.nome)
    if historia is not None:
        while True:    
            
            print(" Você deseja ver a história?")           # Pular História Adicionado
            print("\n [1] - Ver  \n[2] - Pular")
            pergunta = input(" ")
            limpar_tela
            
            if pergunta == "1":
                historia(heroi, boss)
                
                return
                
            elif pergunta == "2":
                    
                print("Você pulou o diálogo.")
                input("Pressione ENTER para continuar...")
                return
    else:
        return
    



def dialogo_slime_rei(heroi, boss):
    print("Perto da saida da floresta você se depara com algo diferente...\n")
    
    dialogo(f"{heroi.nome}: Parece ser um slime gigante e com... uma coroa???\n")
    
    input("Pressione ENTER para continuar...\n")

    print("Você repara que ele parece estar absorvendo os outros slimes ao seu redor e ficando maior...\n")

    dialogo(f"{boss.nome}: Blub?... Blub!")

    input("Pressione ENTER para continuar...\n")

    print(f"Ele está vindo na sua direção!, Você terá que lutar pra passar!")

    input("Pressione ENTER para continuar...\n")

def dialogo_golem(heroi, boss):
    print("Enquanto caminha pela caverna se depara com uma rocha grande caida no chão...\n")

    input("Pressione ENTER para continuar...\n")

    print("A principio você não vê nada demais, porém ao se aproximar da saída, ela começa a se erguer e bloqueia a saída\n")

    input("Pressione ENTER para continuar...\n")

    dialogo(f"{boss.nome}:?... !\n")

    print("Um antigo guardião de pedra que protege as cavernas. Poucas armas conseguem atravessar sua defesa.\n")

    input("Pressione ENTER para continuar...\n")

    print("Você terá que lutar pra passar!")

    input("Pressione ENTER para continuar...\n")


def dialogo_dragao(heroi, boss):
    
    print("Você escuta um barulho estrondoso, capaz de fazer o chão tremer...\n")

    input("Pressione ENTER para continuar...\n")

    print("Uma enorme sombra se ergue diante de dos céus\n")

    input("Pressione ENTER para continuar...\n")

    dialogo(f"{boss.nome}:Rawww !\n")

    print("Uma criatura ancestral que impede a passagem daqueles que desejam alcançar o castelo.\n")

    input("Pressione ENTER para continuar...\n")

    print("Você terá que lutar pra passar!")

    input("Pressione ENTER para continuar...\n")


def boss_final_dialogo(heroi, boss):

    print("\nVocê atravessa o salão do trono.")
    print("O castelo está completamente silencioso.")
    input("Pressione ENTER para continuar...\n")

    print("No fundo do salão, uma figura está sentada em um enorme trono negro.")
    input("Pressione ENTER para continuar...\n")

    dialogo("??? Então... finalmente chegou.")
    dialogo("Derrotou meus generais.")
    dialogo("Sobreviveu às montanhas geladas.")
    dialogo("E chegou até aqui acreditando que eu sou a origem de todo esse caos.")
    dialogo("Mas você ainda não compreendeu a verdade deste mundo.")

    escolha = input(
        "\n1 - Quem é você?"
        "\n2 - Eu vim acabar com isso."
        "\nO que fazer?\n"
    )

    if escolha == "1":

        dialogo("Rei do Caos: Eu sou aquele que tentou lutar contra aquilo que deveriamos apenas aceitar.")

        dialogo("Rei do Caos: E paguei o preço por isso.")

        dialogo("Rei do Caos: Monstros?\nGuerras?\nDestruição?")

        dialogo("Rei do Caos: Tudo isso é apenas consequência.")

        dialogo("Rei do Caos: Do caos que sempre esteve dentro das pessoas.")

    elif escolha == "2":

        dialogo("Rei do Caos: Tão determinado...")

        dialogo("Rei do Caos: Mas você irá apenas falhar como os outros.")

    input("Pressione ENTER para continuar...\n")

    print("O Rei do Caos se levanta lentamente.")
    print("Uma energia sombria começa a envolver o salão.")
    print("A luta vai começar!")
    
    input("Pressione ENTER para continuar...\n")


def copia_heroi_dialogo(heroi, boss):

    print("Um espelho quebrado chama sua atenção.")
    print("Você vê seu reflexo...")
    print("Mas ele não imita seus movimentos.")
    input("Pressione ENTER para continuar...\n")

    print("Seu reflexo começa a se mover sozinho. Uma figura idêntica a você atravessa o espelho..")

    input("Pressione ENTER para continuar...\n")

    dialogo(f"{heroi.nome}: Quem é você?")

    input("Pressione ENTER para continuar...\n")

    dialogo(f"{boss.nome}: Tudo aquilo que você teme se tornar.")
    dialogo(f"{heroi.nome}: Saia do meu caminho.")

    input("Pressione ENTER para continuar...\n")

    print("A sombra ergue a mão.")
    print("Uma energia negra começa a envolver o salão.")
    input("Pressione ENTER para continuar...\n")

    dialogo(f"{boss.nome}: Somente aquele capaz de superar a si mesmo poderá conhecer a verdade do castelo.")
    dialogo(f"{boss.nome}: Mostre-me que você é digno.")

    input("Pressione ENTER para continuar...\n")


def copia_heroi_dialogo2(heroi, boss):

    print("A sombra começa a desaparecer.")
    print("Sombra: Você venceu... mas lembre-se de que jamais poderá se livrar completamente de mim.")
    input("Pressione ENTER para continuar...\n")

    dialogo(f"{heroi.nome}: Acabou...")

    input("Pressione ENTER para continuar...\n")

    dialogo("A sombra desaparece, deixando para trás uma misteriosa chave.")
    print("Item adquirido: Chave da Alma.\n")

    input("Pressione ENTER para continuar...\n")

def dialogo_FINAL_verdadeiro(heroi, boss):

    dialogo(f"{heroi.nome} Agora o mundo está em paz...")

    print("A Chave da Alma em seu bolso começa a brilhar e voa do seu bolso ao trono do rei...")

    input("Pressione ENTER para continuar...\n")

    print("Uma energia explode pelo salão.")
    print("O castelo inteiro começa a tremer.")
    input("Pressione ENTER para continuar...\n")

    print("Por alguns segundos, tudo fica em silêncio.")
    input("Pressione ENTER para continuar...\n")

    print("Então...")
    print("Uma risada ecoa pelo castelo.")
    input("Pressione ENTER para continuar...\n")

    dialogo("Rei do Caos: Finalmente.")

    input("Pressione ENTER para continuar...\n")

    print("O herói olha para trás.")
    print("O Rei do Caos está diante do trono.")
    input("Pressione ENTER para continuar...\n")

    dialogo("Rei do Caos: Você abriu a prisão.")

    input("Pressione ENTER para continuar...\n")

    print("As paredes do castelo começam a rachar.")
    print("Uma enorme energia negra surge do interior do trono.")
    input("Pressione ENTER para continuar...\n")

    dialogo("Rei do Caos: Eu nunca fui o verdadeiro caos.")

    input("Pressione ENTER para continuar...\n")

    dialogo("Rei do Caos: Eu era apenas suas correntes.")

    input("Pressione ENTER para continuar...\n")

    dialogo("Rei do Caos: E agora...")

    print("Uma enorme explosão de energia negra toma conta do salão.")
    input("Pressione ENTER para continuar...\n")

    dialogo("Rei do Caos: Ele está livre.")

    input("Pressione ENTER para continuar...\n")

    print("O castelo inteiro é consumido pela energia sombria.")
    print("Um enorme portal se abre diante de você.")
    input("Pressione ENTER para continuar...\n")

    print("Você sabe que não há mais como voltar atrás.")
    print("Para acabar com o caos, terá que atravessar o portal.")

    input("Pressione ENTER para continuar...\n")

    print("Nova área desbloqueada!")
    print("Abismo\n")
    input("Pressione ENTER para continuar...\n")


def final_ruim(heroi, verdadeiro):
    dialogo("\nO Rei do Caos finalmente cai...")

    input("Pressione ENTER para continuar...\n")
    dialogo("\nPorém o mundo sabe...")
    input("Pressione ENTER para continuar...\n")
    dialogo("\nE você ainda sente...")
    input("Pressione ENTER para continuar...\n")
    dialogo("\nQue as criaturas ainda estão sobre influência de alguma energia...")
    dialogo("\nIsso ainda não parece ter acabado...")
    input("Pressione ENTER para continuar...\n")
    dialogo("\nSerá que alguém conseguirá um dia acabar com essa maldição?  \n...")
    input("Pressione ENTER para continuar...\n")


def final_verdadeiro(heroi, verdadeiro):

    dialogo("\nO Último Rei finalmente cai...")

    input("Pressione ENTER para continuar...\n")
    dialogo("\nAquele abismo onde você e ele se encontravam começa a desaparecer...")
    dialogo("\nSua visão fica preta por alguns segundos...")

    input("Pressione ENTER para continuar...\n")
    dialogo("\nQuando você finalmente consegue ver, o mundo parece limpo novamente")

    dialogo("\nTodos os as criaturas e monstros enfim voltaram ao normal")

    dialogo("\nO mundo está em paz novamente...")
    input("Pressione ENTER para continuar...\n")
    dialogo(f"\nVocê conseguiu salvar a todos da corrupção. \nMeus Parabéns {heroi.nome} você fez o final bom!")
    input("Pressione ENTER para continuar...\n")


def creditos(heroi, verdadeiro):
    from util import LARGURA, Cores
    limpar_tela()

    final = "FINAL VERDADEIRO" if verdadeiro else "FINAL NORMAL"
    cor = Cores.AMARELO if verdadeiro else Cores.CINZA

    linhas = [
        "",
        f"{Cores.CIANO}╔" + "═" * LARGURA + f"╗{Cores.RESET}",
        f"{Cores.CIANO}║{Cores.RESET}" + "RPG OVERWORLD 2".center(LARGURA) + f"{Cores.CIANO}║{Cores.RESET}",
        f"{Cores.CIANO}║{Cores.RESET}" + cor + final.center(LARGURA) + Cores.RESET + f"{Cores.CIANO}║{Cores.RESET}",
        f"{Cores.CIANO}╚" + "═" * LARGURA + f"╝{Cores.RESET}",
        "",
        "SUA JORNADA".center(LARGURA + 2),
        "",
        f"{heroi.nome.upper()}".center(LARGURA + 2),
        f"Nível {heroi.nivel}".center(LARGURA + 2),
        f"Ataque {heroi.ataque}   Defesa {heroi.defesa}".center(LARGURA + 2),
        f"Vida {heroi.vidamax}   Mana {heroi.manamax}".center(LARGURA + 2),
        Cores.AMARELO + f"Ouro {heroi.ouro}".center(LARGURA + 2) + Cores.RESET,
        "",
        "─" * (LARGURA + 2),
        "",
        "Criado por Lucas".center(LARGURA + 2),
        "",
        "Feito em Python, direto no terminal".center(LARGURA + 2),
        "",
        "Obrigado por jogar!".center(LARGURA + 2),
        "",
    ]

    for linha in linhas:        # Uma linha por vez, dá aquele efeito de créditos subindo
        print(linha)
        time.sleep(0.4)

    input("Pressione ENTER para voltar ao menu...")


def fim_de_jogo(heroi, verdadeiro):     # Chamada logo depois de derrotar o último chefe, final bom ou ruim
    limpar_tela()
    if verdadeiro:
        final_verdadeiro(heroi, verdadeiro)
    else:
        final_ruim(heroi, verdadeiro)

    creditos(heroi, verdadeiro)

    from database import marcar_zerado
    marcar_zerado(verdadeiro)       # O slot fica como zerado na tela de saves

    from util import reiniciar_jogo
    reiniciar_jogo()        # Volta pra tela inicial em vez de fechar o jogo


historia_bosses = {
        "Rei Slime": dialogo_slime_rei,
        "Golem Ancestral": dialogo_golem,
        "Dragão de Gelo": dialogo_dragao,
        "Rei do Caos": boss_final_dialogo,

}