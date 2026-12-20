import random, copy, sys
from combate import combateini, combatesys
from inimigos import boss_floresta, boss_caverna, inimigos_caverna, inimigos_floresta, inimigos_montanhasgeladas, boss_montanhasgeladas, inimigos_castelo, boss_castelo_do_caos, boss_abismo
from util import limpar_tela, Cores
from lore import boss_final_dialogo, dialogo_FINAL_verdadeiro
dialogo2_boss = False
import progresso

class Progressao:

    def __init__(self, nome, lista_inimigos, boss, proximo_cenario):
        self.nome = nome
        self.lista_inimigos = lista_inimigos
        self.boss = boss
        self.bossderrotado = False
        self.progresso = 0
        self.lutas_para_boss = 5
        self.boss_especial_derrotado = False
        self.proximo_cenario = proximo_cenario

    def __eq__(self, outro):
        if not isinstance(outro, Progressao):
            return NotImplemented
        return self.nome == outro.nome

    def __hash__(self):
        return hash(self.nome)

    def explorar(self, heroi):
        inimigoaleatório = copy.deepcopy(random.choice(self.lista_inimigos))
        combateini(heroi, inimigoaleatório)
        return
            
    def chamarboss(self, heroi):
        global dialogo2_boss
        
        if not self.bossderrotado and self.progresso >= self.lutas_para_boss:
            inimigo = copy.deepcopy(self.boss[0])
            inimigo.nome = f"{Cores.VERMELHO}{inimigo.nome}{Cores.RESET}"

        # Desligar acampamento dentro do castelo e do abismo (depois do Último Rei ele oferecia acampar, e a emboscada quebrava o jogo porque o abismo não tem inimigos)
        
            if self == zona4_castelo_do_caos or self == zona5_abismo:
            
                from combate import set_acampamento
                set_acampamento(False)

        # Função dialogo bosses
            
            from lore import historia_bosses_f
            historia_bosses_f(heroi, self.boss[0])

            combatesys(heroi, inimigo)
                        
            if progresso.final_verdadeiro and dialogo2_boss == False:
                    dialogo_FINAL_verdadeiro(heroi, inimigo)
                    dialogo2_boss = True
            
    
    def chamar_boss_especial(self, heroi):
        if heroi.zona_atual == zona4_castelo_do_caos:
            
            from eventos import evento_raid_vila_destruida
            evento_raid_vila_destruida(heroi)
            heroi.vida = heroi.vidamax
            heroi.mana = heroi.manamax
            tela_recompensa_furia(heroi, "???", 2, restaurou=True)
            return

        inimigo = copy.deepcopy(self.boss[1])
        inimigo.nome = f"{Cores.VERMELHO}{inimigo.nome}{Cores.RESET}"
        combatesys(heroi, inimigo)
        if inimigo.vida <= 0:
            tela_recompensa_furia(heroi, self.boss[1].nome, 2)
            return

    def avançarjogo(self):
        self.progresso +=1


# 1. Zonas
zona5_abismo = Progressao("Abismo do Rei", None, boss_abismo, proximo_cenario=None)
zona4_castelo_do_caos = Progressao("Castelo do Caos", inimigos_castelo, boss_castelo_do_caos, proximo_cenario=zona5_abismo)   # Cavaleiros sombrios, etc /  final boss
zona3_montanhagelada = Progressao("Montanha Congelada", inimigos_montanhasgeladas, boss_montanhasgeladas, proximo_cenario=zona4_castelo_do_caos)   
zona2_caverna = Progressao("Caverna Sombria", inimigos_caverna, boss_caverna, proximo_cenario=zona3_montanhagelada)
zona1_floresta = Progressao("Floresta Verde", inimigos_floresta, boss_floresta, proximo_cenario=zona2_caverna)


zona_atual = zona1_floresta # nome, lista_inimigos, boss, proximo_cenario):
inimigos_acampamento = zona_atual.lista_inimigos  # Faz os inimigos do acampamento serem sempre baseados no local ondem você está, porém vou pensar ainda se eixo essa opção, pois pode ser chato ficar lutando toda hora

# Pensar se vai ter luta ou não no acampamento, para deixar mais dificil, ou não ter para ser menos repetitivo

def tela_recompensa_furia(heroi, nome_boss, ganho, restaurou=False):
    # Antes era só um print dizendo +0.5, mas o jogo somava 0.3 (e 0.1 no castelo), e isso dava menos de 1 de Fúria por golpe
    from util import LARGURA
    limpar_tela()
    C, R, A, V = Cores.CIANO, Cores.RESET, Cores.AMARELO, Cores.VERDE

    antes = 12 + int(heroi.focogen)       # Média de Fúria por golpe recebido (10 a 14 + bônus)
    heroi.focogen += ganho
    depois = 12 + int(heroi.focogen)

    print(f"{C}╔" + "═" * LARGURA + f"╗{R}")
    print(f"{C}║{R}{A}" + "CHEFE ESPECIAL DERROTADO!".center(LARGURA) + f"{R}{C}║{R}")
    print(f"{C}║{R}" + nome_boss.center(LARGURA) + f"{C}║{R}")
    print(f"{C}╚" + "═" * LARGURA + f"╝{R}")
    print()
    print(f"  {Cores.ROXO}Sua Fúria ficou mais forte!{R}")
    print(f"  Fúria por golpe recebido: {antes} -> {V}{depois}{R}")
    if restaurou:
        print(f"\n  {V}Seu HP e MP foram restaurados!{R}")
    print()
    input("  Pressione ENTER para continuar...")


def hud_mundo(heroi):
    from util import limpar_tela, LARGURA, barra_hp, barra_mp
    from inimigos import reducao_do_heroi
    limpar_tela()

    zona = heroi.zona_atual
    C, R = Cores.CIANO, Cores.RESET

    # ---------- Nome da área (mesma caixa da tela inicial) ----------
    print(f"╔" + "═" * LARGURA + f"╗")
    print(f"║" + zona.nome.upper().center(LARGURA) + f"║")
    print(f"╚" + "═" * LARGURA + f"╝")
    print()

    # ---------- Herói ----------
    nivel = f"Nível {heroi.nivel}"
    print(f"  {heroi.nome.upper()}" + nivel.rjust(LARGURA - len(heroi.nome) - 2))      # Nome na esquerda e nível na direita
    print(f"  HP [{barra_hp(heroi.vida, heroi.vidamax)}] {int(heroi.vida)}/{heroi.vidamax}")
    print(f"  MP [{barra_mp(heroi.mana, heroi.manamax)}] {int(heroi.mana)}/{heroi.manamax}")
    print()

    defesa = f"  Defesa {heroi.defesa} ({reducao_do_heroi(heroi):.0%})"      # Mostra quanto de dano a defesa segura
    print(f"  Ataque {heroi.ataque:<8}{defesa:<22}{Cores.AMARELO}        Ouro {heroi.ouro}{R}")
    print()

    # ---------- Progresso da área ----------
    total     = zona.lutas_para_boss
    progresso = min(zona.progresso, total)     # Depois do chefe o progresso passa de 5, mas a barra não pode passar do tamanho
    tamanho   = 20
    preenchido = int((progresso / total) * tamanho) if total else 0
    barra = f"{Cores.VERDE}" + "█" * preenchido + f"{R}" + "-" * (tamanho - preenchido)

    if zona.lista_inimigos is None:     # Abismo não tem lutas antes do chefe, então nem mostra a barra
        print(f"  Chefe final: {Cores.VERMELHO}esperando por você!{R}")
    else:
        print(f"  Lutas [{barra}] {progresso}/{total}")

    if zona.lista_inimigos is None:
        pass
    elif zona.bossderrotado:
        print(f"  Chefe: {Cores.VERDE}derrotado{R}")
    elif zona.progresso >= total:
        print(f"  Chefe: {Cores.VERMELHO}esperando por você!{R}")
    else:
        faltam = total - zona.progresso
        print(f"  Chefe: aparece em {faltam} luta(s)")
    print()

    # ---------- Opções (o texto muda conforme o momento da área) ----------
    print(f"{C}" + "─" * (LARGURA + 2) + f"{R}")

    if zona.lista_inimigos is None:     # Abismo: só existe a luta final
        print(f"  [1] {Cores.VERMELHO}Enfrentar o Último Rei{R}")
    elif not zona.bossderrotado and zona.progresso >= total:
        print(f"  [1] {Cores.VERMELHO}Enfrentar o CHEFE da área{R}")
    elif zona.bossderrotado and (zona.boss_especial_derrotado or len(zona.boss) < 2):     # Só fala que acabou quando não sobrou nem o chefe especial
        print(f"  [1] Indisponível  {Cores.CINZA}(área concluída){R}")
    else:
        print("  [1] Explorar Zona")

    if zona.bossderrotado and zona.proximo_cenario:
        print(f"  [2] {Cores.VERDE}Ir para a Próxima Zona{R}")
    elif zona.proximo_cenario:
        print(f"  {Cores.CINZA}[2] Ir para a Próxima Zona (derrote o chefe){R}")

    print("  [0] Voltar ao Menu")
    print(f"{C}" + "─" * (LARGURA + 2) + f"{R}")

    print()
    return input("  Qual sua decisão? ")

def menumundo(heroi):   
    while True:
        limpar_tela()

        opcao = hud_mundo(heroi)

        if opcao == "1" and heroi.zona_atual == zona5_abismo:
            heroi.zona_atual.progresso = 5
            print("  A luta final irá começar, esteja preparado!")
            input("  Pressione ENTER para continuar...")       # A luta em si acontece no if de baixo, se chamar aqui também o boss aparece 2 vezes

        if opcao == "1":
            if heroi.zona_atual.bossderrotado == False:
                if heroi.zona_atual.progresso >= 5:
                    heroi.zona_atual.chamarboss(heroi)
                    heroi.zona_atual.bossderrotado = True
                    from database import salvar_heroi
                    salvar_heroi(heroi)

                    # Final do jogo logo depois do último chefe
                    from lore import fim_de_jogo
                    if heroi.zona_atual == zona5_abismo:
                        fim_de_jogo(heroi, verdadeiro=True)
                    elif heroi.zona_atual == zona4_castelo_do_caos and not progresso.final_verdadeiro:
                        fim_de_jogo(heroi, verdadeiro=False)

                    print("  Jogo salvo automaticamente!")
                    input("  Pressione ENTER para continuar...")
                    return

                else:
                    heroi.zona_atual.explorar(heroi)

            elif heroi.zona_atual.bossderrotado == True and heroi.zona_atual.progresso >= 6 and not heroi.zona_atual.boss_especial_derrotado:
                while True:
                    escolha = input("  Você sente uma sensação estranha....\n  [ALERTA][PERIGO] Algo MUITO PODEROSO parece estar vindo para lutar contra você!\n  [1] - Lutar\n  [2] - Sair\n")
                    if escolha == "1":
                        heroi.zona_atual.chamar_boss_especial(heroi)
                        heroi.zona_atual.boss_especial_derrotado = True
                        from database import salvar_heroi
                        salvar_heroi(heroi)
                        print("  Jogo salvo automaticamente!")
                        input("  Pressione ENTER para continuar...")
                        return

                    elif escolha == "2":
                        return

                    else:
                        print("  Comando não existe...")
                        input("  Pressione ENTER para continuar...")
                    
            else:
                print("  Você já explorou a área e pode seguir em frente!")
                input("  Pressione ENTER para continuar...")
            

        elif opcao == "2":
            if heroi.zona_atual.bossderrotado and heroi.zona_atual.proximo_cenario:
                while True:
                    escolha = input("  Após sair da Área não poderá voltar...\n  [1] - Mudar de Área\n  [2] - Voltar\n")
                    if escolha == "1":
                        # Os finais agora rodam logo depois do chefe (fim_de_jogo), aqui só sobra a viagem normal

                        if heroi.zona_atual == zona4_castelo_do_caos and progresso.final_verdadeiro:
                            heroi.zona_atual = heroi.zona_atual.proximo_cenario
                            heroi.vila_atual.nome = "Vila Indisponível"
                            print(f"  Você viajou para {heroi.zona_atual.nome}!")
                            input("  Pressione ENTER para continuar...")
                            return

                        else:

                            heroi.zona_atual = heroi.zona_atual.proximo_cenario
                            heroi.vila_atual = (heroi.vila_atual.proximavila)
                            print(f"  Você viajou para {heroi.zona_atual.nome}!")
                            input("  Pressione ENTER para continuar...")
                            return

                    elif escolha == "2":
                        return

                    else:
                        print("  Comando não existe...")
                        input("  Pressione ENTER para continuar...")
            else:
                print("  Explore a Zona primeiro")
                print("  Você precisa derrotar o  desta zona para avançar!")
                input("  Pressione ENTER para continuar...")

        elif opcao == "0":
            return