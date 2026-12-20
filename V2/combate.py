import random
import sys 
from util import Cores, limpar_tela, barra_hp, barra_mp, barra_furia, largura, acampamento_ativo, set_acampamento
from itens import usaritem
from magias import usarmagia, listamagias
from habilidades import usarfoco , listahabilidades
levantou_defesa = False
usou_habilidade = False

# Defender não servia pra nada além de segurar dano. Agora também recupera um pouco, assim vale a pena defender e preparar o próximo golpe
DEFENDER_FURIA = 10     # Fúria extra ao defender
DEFENDER_MANA = 0.10    # 10% do MP máximo ao defender

def combateini(heroi, inimigo):   # Heroi e inimigo dentro do parenteses, recebem os dados que foram enviados em ordem no parenteses do main

    while True:
        limpar_tela()
        print(f"{Cores.VERMELHO}======Um inimigo apareceu!======{Cores.RESET}\n")
        inimigo.mostrar_status()
        escolha = input("\n  Qual sua decisão? \n[1] - Lutar\n[2] - Fugir (Chance de 50%)\n")

        if escolha == "1":
                
                combatesys(heroi, inimigo)          # Como o combateINI já recebeu os dados, aqui só peço para ele compartilhar os dados com a outra função
                return

        elif escolha == "2":
            testefugir = random.randint(1, 10) 

            if testefugir >= 5:
                print("  Você fugiu com sucesso")
                input("  Pressione ENTER para continuar...")
                break

            else:

                print("  Você não conseguiu fugir e terá que lutar")
                input("  Pressione ENTER para continuar...")
                combatesys(heroi, inimigo)
                return

def combatehud(heroi, inimigo): 
    print(f"{heroi.nome}")
    print(f"HP [{barra_hp(heroi.vida, heroi.vidamax)}] "f"{int(heroi.vida)}/{heroi.vidamax}")
    print(f"MP [{barra_mp(heroi.mana, heroi.manamax)}] "f"{int(heroi.mana)}/{heroi.manamax}")
    print(f"Fúria [{barra_furia(heroi.foco, heroi.focomax)}] "f"{int(heroi.foco)}/{heroi.focomax}")
    print(f"Ataque: {heroi.ataque}       Defesa: {heroi.defesa}")
    print(inimigo.texto_resistencias())
    print("=" * largura)
    print(f"{inimigo.nome}")
    print(f"HP [{barra_hp(inimigo.vida, inimigo.vidamax)}] "f"{int(inimigo.vida)}/{inimigo.vidamax}")
    print(f"Ataque: {inimigo.ataque}")      # Posteriormente na proxima versão colocar na HUD a defesa dos monstros de cada um, pois vai ajudar a deixar o combate mais complexo, alguns melhores contra espada e outros contra magia


    if heroi.contador_gelo > 0:
        if heroi.contador_gelo == 1:
            print("\n  Você será paralisado no próximo turno!")
        else:
            print(f"\n  Turnos até ser paralisado: {heroi.contador_gelo - 1}")
    elif heroi.contador_gelo == 0 and inimigo.skill_stun:
        print("\n  Você será paralisado agora!")

def combatesys(heroi, inimigo):
    while True:
        while heroi.vida > 0 and inimigo.vida > 0:
            limpar_tela()
            combatehud(heroi, inimigo)
            turnojogador = False

            if heroi.turnos_stun >= 1:      # Paralisado: o menu nem aparece
                print("\n  Você está paralisado e não consegue agir nesse turno!")
                input("\n  Pressione ENTER para continuar...")
                heroi.turnos_stun -= 1
                turnojogador = True         # O turno passa e o inimigo ataca

            else:   # Sistema padrão escolhas jogador
                print("\n  Qual sua decisão?")
                lutar = input(f"\n  [1] Atacar [2] Defender [3] Lançar Magia [4] Usar Item [5] - Usar Habilidade\n")

                if lutar == '1':
                    turnojogador = True
                    heroi.atacar(inimigo)

                elif lutar == "2":
                    turnojogador = True
                    global levantou_defesa
                    levantou_defesa = True
                    heroi.foco = int(min(heroi.focomax, heroi.foco + DEFENDER_FURIA))
                    heroi.mana = int(min(heroi.manamax, heroi.mana + heroi.manamax * DEFENDER_MANA))
                    print(f"\n  Você levanta a guarda e respira: +{DEFENDER_FURIA} de Fúria e +{int(heroi.manamax * DEFENDER_MANA)} de MP")

                elif lutar == "3":
                    if heroi.mana >= 15:        # Custo da magia mais barata
                        turnojogador = usarmagia(heroi, inimigo)
                    else:
                        print("\n  Você precisa de pelo menos 15 de mana!")
                        input("\n  Pressione ENTER para continuar...")

                elif lutar == '4':
                    turnojogador = usaritem(heroi)      # Agora gasta o turno. Antes a poção era de graça e dava pra curar e atacar no mesmo turno

                elif lutar == "5":
                    if heroi.foco >= 25:
                        global usou_habilidade
                        turnojogador = usarfoco(heroi, inimigo)
                        usou_habilidade = turnojogador # Agora só ativa se o turno do jogador for ativado

                    else:
                        print("\n  Você precisa de pelo menos 25 de fúria!")
                        input("\n  Pressione ENTER para continuar...")

            if turnojogador and inimigo.vida > 0:           # Comando de ataque inimigo dentro da classe dele
                inimigo.atacar(heroi)     # Foco do heroi é gerado no comando de atacar do inimigo / Assim caso a ação se repita, o foco gera também
                if inimigo.habilidade is not None:
                    for habilidade in inimigo.habilidade:
                        habilidade(heroi, inimigo)      # Habilidade só é executada caso a vida do boss esteja no nivel correto conforme ele mesmo dispor

                levantou_defesa = False
                usou_habilidade = False
                
        # Logica Game over

        else:
            if heroi.vida <= 0:
                # Procura Pedra da Vida no inventário
                pedra = next(
                    (item for item in heroi.inventario
                    if getattr(item, "tipo", None) == "revive" and item.quantidade > 0),
                    None)

                if pedra:
                    heroi.vida = heroi.vidamax // 2
                    heroi.removeritem(pedra)
                    print(f"\n[{pedra.nome}] brilha e se desfaz!")
                    print(f"  Você revive com {heroi.vida}/{heroi.vidamax} de HP.")
                    input("  Pressione ENTER para continuar...")
                    # Continua o combate: reentra no while
                    continue
                    
                else:
                    print("\n  Seu HP foi reduzido a 0, Você perdeu...\n[GAME OVER]\n")

                    while True:
                        escolha3 = input("  Continuar? (s/n)")
                        if escolha3 == "s":
                            from util import reiniciar_jogo
                            reiniciar_jogo()        # Volta para a tela inicial (Novo Jogo / Carregar) com o jogo zerado
                        elif escolha3 == "n":
                            sys.exit()

                        else:
                            print("  Comando invalido")

            # Logica vecer batalha 

            elif inimigo.vida <= 0:
                inimigo.skill_stun = False
                limpar_tela()

                print(f"\n  Você derrotou o inimigo e recebeu {Cores.AMARELO}{inimigo.ouro} de OURO{Cores.RESET} e {inimigo.xp} de XP")

                heroi.ouro += inimigo.ouro
                heroi.xp += inimigo.xp
                heroi.foco = 0

                input("\n  Pressione ENTER para continuar...\n")

                heroi.subirnivel(listahabilidades, listamagias)

                import progresso

                if progresso.avancar_jogo:
                    heroi.zona_atual.avançarjogo()

                # Evento acampamento
                if acampamento_ativo():
                    from eventos import acampamento

                    while True:
                        limpar_tela()
                        
                        from util import LARGURA
                        C, R = Cores.CIANO, Cores.RESET

                        print(f"{C}╔" + "═" * LARGURA + f"╗{R}")
                        print(f"{C}║{R}" + "acampamento".upper().center(LARGURA) + f"{C}║{R}")
                        print(f"{C}╚" + "═" * LARGURA + f"╝{R}")
                        print()
                        print("  Depois da batalha, você encontra um local para acampar...")
                        print("  [1] - Acampar (Restaura 30% HP/MP) Risco de evento")
                        print("  [2] - Voltar")

                        escolha = input("\nOque fazer? ")

                        if escolha == "1":
                            acampamento(heroi)
                            return

                        elif escolha == "2":
                            return

                        else:
                            print("  Opção invalida")
                            input("\n  Pressione ENTER para continuar...")

                return