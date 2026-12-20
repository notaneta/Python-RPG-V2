from telas import menujogo
from heroi import Heroi
from database import menu_principal, criar_banco
from util import limpar_tela, Cores, LARGURA

criar_banco() 
limpar_tela()
heroi = menu_principal()
if heroi is None:
    limpar_tela()


def _cabecalho(titulo):
    print(f"{Cores.CIANO}╔" + "═" * LARGURA + f"╗{Cores.RESET}")
    print(f"{Cores.CIANO}║{Cores.RESET}" + f"{titulo.center(LARGURA)}" + f"{Cores.CIANO}║{Cores.RESET}")
    print(f"{Cores.CIANO}╚" + "═" * LARGURA + f"╝{Cores.RESET}")

def intro():
    limpar_tela()
    _cabecalho("RPG OVERWORLD 2")
    print()
    print()
    print(f"  Há muitos anos, uma estranha energia começou a consumir o reino.")
    print(f"  Criaturas antes pacíficas se tornaram violentas, antigos guardiões despertaram e as montanhas foram tomadas por um inverno eterno.")
    print(f"  No centro de tudo, encontra-se um antigo castelo, governado por uma figura conhecida como Rei do Caos.")
    print(f"  Muitos aventureiros tentaram derrotá-lo.")
    print(f"  Nenhum retornou.")
    print(f"  Agora, uma nova jornada começa.")
    print( )
    print()
    print("  Antes de começar sua jornada, leia atentamente")
    print("  as regras e informações abaixo.")
    print()

def mostrar_tutorial(heroi):
    # ---------- Tela 1: Objetivo ----------
    limpar_tela()
    _cabecalho("REGRAS E INFORMAÇÕES")
    print()
    print(f"  {Cores.AMARELO}Objetivo principal:{Cores.RESET}")
    print("  Avance pelas áreas do mundo, enfrente seus inimigos")
    print("  e derrote os chefes que bloqueiam seu progresso.")
    print()
    print(f"  {Cores.AMARELO}Total de áreas:{Cores.RESET} 4 áreas principais")
    print()
    print(f"  {Cores.AMARELO}Objetivo final:{Cores.RESET} Chegue até a 4ª área e enfrente o Boss Final.")
    print()
    input("  Pressione ENTER para continuar...")

    # ---------- Tela 2: Combate ----------
    limpar_tela()
    _cabecalho("SISTEMA DE COMBATE")
    print()
    print(f"  {Cores.VERDE}•{Cores.RESET} NOVA Mecânica, DEFENDER, o ataque do inimigo é diminuido pela metade e você recupera Fúria e MP.")
    print(f"  {Cores.VERDE}•{Cores.RESET} NOVA Mecânica, DANO da Habilidade é proporcional ao ataque base do Heroí.")
    print(f"  {Cores.VERDE}•{Cores.RESET} NOVA Mecânica, DANO da Mágia é escalado conforme sua mana MAX total.")
    print(f"  {Cores.VERDE}•{Cores.RESET} NOVA Mecânica, Fúria não é gerada no turno que usou uma Habilidade.")
    print(f"  {Cores.VERDE}•{Cores.RESET} Derrote {Cores.AMARELO}5 inimigos{Cores.RESET} para liberar a batalha contra o chefe da área.")
    print(f"  {Cores.VERDE}•{Cores.RESET} Derrotar o chefe permite que você progrida para a próxima área.")
    print(f"  {Cores.VERDE}•{Cores.RESET} Chefes possuem habilidades especiais que podem mudar o rumo da batalha.")
    print(f"  {Cores.VERDE}•{Cores.RESET} {Cores.VERMELHO}Chefes Especiais{Cores.RESET} podem ser encontrados após derrotar o 1º chefe da área.")
    print(f"  {Cores.VERDE}•{Cores.RESET} Chefes Especiais são bem mais rigorosos, porém recompensam com algo valioso.")
    print()
    input("  Pressione ENTER para continuar...")

    # ---------- Tela 3: Status ----------
    limpar_tela()
    _cabecalho("SEUS STATUS")
    print()
    heroi.mostrar_status()
    print()
    input("  Pressione ENTER para continuar...")

    # ---------- Tela 4: Despedida ----------
    limpar_tela()
    _cabecalho("SUA JORNADA COMEÇA AGORA")
    print()
    print(f"  As forças do {Cores.VERMELHO}Rei do Caos{Cores.RESET} estão avançando,")
    print(f"  e somente {Cores.VERDE}você{Cores.RESET} poderá impedir que este mundo seja destruído.")
    print()
    print(f"  {Cores.AMARELO}Prepare-se. Explore. Evolua. Lute.{Cores.RESET}")
    print()
    print(f"  Boa sorte, herói.")
    print()
    input("  Pressione ENTER para iniciar sua jornada...")

def main():
    limpar_tela()

    # Introdução
    intro()

    while True:     # Só sai quando tiver um nome de verdade, sem aceitar em branco
        nome = input("  Qual é o seu nome, aventureiro?: ").strip()
        if not nome:
            print(f"  {Cores.VERMELHO}O nome não pode ficar em branco!{Cores.RESET}")
        elif len(nome) > 15:
            print(f"  {Cores.VERMELHO}Nome muito grande, use até 15 letras.{Cores.RESET}")      # Nome gigante quebrava o alinhamento da HUD
        else:
            break

    jogador = Heroi(nome)


    # Pergunta do tutorial
    while True:
        resposta = input("\n  Deseja ler o rápido tutorial? (s/n): ").strip().lower()
        if resposta == "s":
            mostrar_tutorial(jogador)
            break
        elif resposta == "n":
            print()
            print(f"  {Cores.CINZA}Sem problemas. Boa sorte, {jogador.nome}.{Cores.RESET}")
            input("  Pressione ENTER para continuar...")
            break
        else:
            print(f"  {Cores.VERMELHO}Comando inválido.{Cores.RESET} Digite 's' ou 'n'.")

    # Entra no jogo
    menujogo(jogador)

# Ponto de entrada
if __name__ == "__main__":
    try:
        main()
    except Exception:
        import traceback
        traceback.print_exc()
        input("\nPressione Enter para sair...")


# Melhorado HUD e Interface do jogo em todo
# Adicionado e melhorado nova História e lore
# Função Dialogo bosses
# magias_do_boss = ??? Dano da magia do boss aumentado
# HUD do jogo melhorada

# corrigir nome do jogador pode ser em branco / Corrigido
# Limpar acampamento    / Corrigido
# Arrumar bandido
# Flag da fúria fica ativa mesmo se eu não usar uma habilidade / Corrigido
#  Parabéns! Você venceu a luta e sua geração de Fúria aumentou em +0.5 ( Melhorar tela ) / Feito
