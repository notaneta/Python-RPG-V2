import random
from lore import dialogo
from util import calcular_dano, Cores, pintar

# Variáveis antigas de aviso. Não são mais usadas (os avisos agora ficam guardados em boss.usadas),
# mas continuam aqui para não quebrar algum arquivo que ainda importe elas

texto_lobo = True
veneno = False
acabou_de_ativar = False
frase_golem = False
frase_sombra = False
frase_sombra2 = False

# ============================================================
# ARMADURA E RESISTÊNCIA MÁGICA DOS INIMIGOS
# defesa        = armadura (reduz dano de espada e habilidade)
# defesa_magica = resistência mágica (reduz dano de magia)
# Os dois são uma fração entre 0 e 1:  0.3 = leva 30% a menos / 1 = imune (dano mínimo 1)
# A conta fica em util.calcular_dano
# ============================================================

# ============================================================
# DEFESA DO HERÓI EM PORCENTAGEM
# Antes:  dano = ataque do inimigo - defesa do herói   (com amuletos, quase tudo virava 1 de dano)
# Agora:  redução = defesa / (defesa + DEFESA_K)
#         defesa  25 -> 20%     defesa 100 -> 50%     defesa 200 -> 67%     defesa 400 -> 80% (teto)
# Cada ponto de defesa continua valendo, mas vale um pouco menos que o anterior, e nunca chega em 100%
# Para deixar o jogo mais fácil DIMINUA o DEFESA_K, para deixar mais difícil AUMENTE
# ============================================================

DEFESA_K = 100
REDUCAO_MAXIMA = 0.8

def reducao_do_heroi(heroi):        # Devolve a fração de dano que a defesa do herói segura (0.5 = 50%)
    defesa = max(0, heroi.defesa)
    return min(REDUCAO_MAXIMA, defesa / (defesa + DEFESA_K))

def dano_no_heroi(heroi, dano_bruto, ignora_defesa=False):
    # TODO dano que o herói recebe de golpe passa por aqui: ataque normal e habilidade de boss
    # ignora_defesa=True é para magia e golpe especial: a defesa não segura, mas o Defender ainda corta pela metade
    from combate import levantou_defesa
    if ignora_defesa:
        dano = calcular_dano(dano_bruto, 0)
    else:
        dano = calcular_dano(dano_bruto, reducao_do_heroi(heroi))
    if levantou_defesa:
        dano = max(1, dano // 2)
    return dano


class Monstro:

    def __init__(self, nome, vida, ataque, ouro, xp, defesa=0, defesa_magica=0):

        self.nome = nome
        self.vida = vida
        self.vidamax = vida
        self.ataque = ataque
        self.ouro = ouro
        self.xp = xp
        self.defesa = defesa
        self.defesa_magica = defesa_magica
        self.skill_stun = False

    def texto_resistencias(self):       # Usado no mostrar_status e na HUD do combate
        return f"Armadura: {round(self.defesa * 100)}%   Res. Mágica: {round(self.defesa_magica * 100)}%"

    def mostrar_status(self):
        print(f"============ {Cores.VERMELHO}INIMIGO{Cores.RESET} ============")
        print(f"Nome: {self.nome}")
        print(f"Vida: {self.vida}/{self.vidamax}")
        print(f"Ataque: {self.ataque}")
        print(self.texto_resistencias())

    def atacar(self, heroi):            # Um atacar só: Inimigo e Boss herdam este (antes eram duas cópias iguais)
        from combate import levantou_defesa, usou_habilidade
        ataquefinal = dano_no_heroi(heroi, self.ataque)
        heroi.vida -= ataquefinal

        if levantou_defesa:
            print(f"\nVocê se defende! O {self.nome} te ataca causando apenas {ataquefinal} de dano")
        else:
            print(f"\nO {self.nome} te ataca causando {ataquefinal} de dano")

        if not usou_habilidade:         # Foco do heroi dentro do ataque do inimigo para garantir que seja gerado caso atacar 2 vezes
            heroi.foco = int(min(100, heroi.foco + (random.randint(10, 14) + heroi.focogen * 1.02)))

        input("\nPressione ENTER para continuar...")    # CORRIGIDO: a pausa ficava dentro do if e sumia quando o herói usava habilidade


class Inimigo(Monstro):
    def __init__(self, nome, vida, ataque, ouro, xp, defesa=0, defesa_magica=0) :
        super().__init__(nome, vida, ataque, ouro, xp, defesa, defesa_magica) # Herdou os parametros de monstro
        self.habilidade = None

    def usar_habilidade(self, heroi):
        pass

class Boss(Monstro):
    def __init__(self, nome, vida, ataque, ouro, xp, habilidade, defesa=0, defesa_magica=0) :
        super().__init__(nome, vida, ataque, ouro, xp, defesa, defesa_magica)
        self.habilidade = habilidade
        self.habilidade_usada = False
        self.skill_stun = False
        self.usadas = set()     # Guarda o NOME de cada habilidade/aviso que já aconteceu nessa luta.
                                # Com um habilidade_usada só, a primeira habilidade de um boss bloqueava a segunda
        self.sangramento = 0        # Adagas do Mercenário
        self.maldicao_turnos = 0    # Maldição do Necromante
        self.maldicao_recarga = 0

    def usar_habilidade(self, heroi):
        if self.habilidade_usada == False:
            self.habilidade(heroi,self)

def slime_absorção(heroi, boss):
    if boss.habilidade_usada == False and boss.vida <= boss.vidamax * 0.50:
        cura = random.randint(70, 80)      # era 99-110, curava quase um terço da vida dele
        boss.vida = min(boss.vidamax, boss.vida + cura)
        print(pintar("O Rei Slime absorveu a massa de outros slimes ao redor de si!", Cores.VERMELHO))
        print(f"{Cores.VERDE}Rei Slime recuperou {cura} de HP!{Cores.RESET}")
        input("\nPressione ENTER para continuar...")
        boss.habilidade_usada = True

def frenesi_lobo(heroi, boss):
    if boss.vida <= boss.vidamax * 0.60:
        if "aviso_frenesi" not in boss.usadas:      # Antes era a variável global texto_lobo: o aviso só aparecia na primeira luta do jogo
            boss.usadas.add("aviso_frenesi")
            print(pintar(f"O {boss.nome} entrou em frenesi, e vai atacar 2 vezes por turno agora!", Cores.VERMELHO))
            input("\nPressione ENTER para continuar...")
        if heroi.vida > 0:
            print(pintar(f"\n{boss.nome} está em frenesi", Cores.VERMELHO))
            boss.atacar(heroi)

def golem_defesa_magica(heroi, boss):
    if boss.habilidade_usada == False and boss.vida <= boss.vidamax * 0.40:
        print(pintar("O Golem se tornou ivulnerável a magias", Cores.VERMELHO))
        print(pintar("Mas sua defesa física caiu o tornando vulnerável!", Cores.VERMELHO))
        boss.defesa = 0             # Armadura 0%
        boss.defesa_magica = 1      # Res. Mágica 100%
        input("\nPressione ENTER para continuar...")
        boss.habilidade_usada = True

def golem_defesa(heroi, boss):
    if "aviso_golem" not in boss.usadas:
        boss.usadas.add("aviso_golem")
        print(pintar(f"O {boss.nome} parece ser muito resistente a golpes físicos!", Cores.VERMELHO))
        print(pintar("Você terá que pensar em algum modo de causar dano!", Cores.VERMELHO))
        input("\nPressione ENTER para continuar...")

def furia_dragão(heroi, boss):
    if boss.habilidade_usada == False and boss.vida <= boss.vidamax * 0.40: # Vida abaixo de 40%
        print(pintar("O Dragão de gelo entrou em Fúria!", Cores.VERMELHO))
        boss.ataque = int(boss.ataque * 1.40)
        print(pintar(f"Ataque aumentou para {boss.ataque}", Cores.VERMELHO))
        boss.habilidade_usada = True
        input("\nPressione ENTER para continuar...")

def casulo_sombrio(heroi, boss):
    if "casulo" not in boss.usadas and boss.vida <= boss.vidamax * 0.30: # Vida abaixo de 30%
        boss.usadas.add("casulo")
        print(pintar(f"A {boss.nome} se envolveu em uma teia gigante.\nA armadura dela aumentou em +40% mas o ataque dela diminuiu em -15", Cores.VERMELHO))
        boss.ataque -= 15
        boss.defesa = min(0.9, boss.defesa + 0.4)       # Teto de 90% para não ficar imune
        input("\nPressione ENTER para continuar...")

def veneno_ancestral(heroi, boss):
    if boss.vida > boss.vidamax * 0.50:     # Só começa com a aranha abaixo de 50% de vida
        return

    if "aviso_veneno" not in boss.usadas:   # CORRIGIDO: o aviso repetia todo turno
        boss.usadas.add("aviso_veneno")
        print(pintar("A aranha se enfureceu e seus ataques causarão veneno agora!", Cores.VERMELHO))
        input("\nPressione ENTER para continuar...\n")

    if heroi.turnos_veneno <= 0 and random.randint(1, 10) >= 5:
        heroi.turnos_veneno = 3
        print(pintar(f"{heroi.nome} foi envenenado por 3 turnos!", Cores.VERDE))      # Veneno em verde
        input("\nPressione ENTER para continuar...\n")

    if heroi.turnos_veneno > 0:             # CORRIGIDO: antes era a variável global veneno, que nunca voltava para False (veneno eterno)
        dano = random.randint(20, 30)       # Veneno ignora defesa e Defender
        heroi.vida -= dano
        heroi.turnos_veneno -= 1
        print(pintar(f"{heroi.nome} recebeu {dano} de dano do veneno...", Cores.VERDE))
        print(pintar(f"Turnos restante até acabar veneno {heroi.turnos_veneno}", Cores.VERDE))
        input("\nPressione ENTER para continuar...\n")

def tempestade_Glacial(heroi, boss):
    # Ativação
    if not boss.habilidade_usada and boss.vida <= boss.vidamax * 0.50:
        print(pintar("Ymir usou TEMPESTADE GLACIAL.", Cores.CIANO))      # Gelo em ciano, azul ficou só para as magias do herói
        print(pintar("Ymir congela o campo de batalha.", Cores.CIANO))
        input("\nPressione ENTER para continuar...\n")
        print(pintar("Ele irá te congelar de 3 em 3 turnos, causando dano e te deixando paralisado por 1 turno...", Cores.CIANO))
        input("\nPressione ENTER para continuar...\n")
        heroi.contador_gelo = 3   # 3 turnos até o stun
        boss.habilidade_usada = True
        boss.skill_stun = True
        return

    if not boss.skill_stun:
        return

    # Turno do stun
    if heroi.contador_gelo == 0:
        dano = random.randint(10, 24)
        heroi.vida -= dano
        heroi.turnos_stun = 1
        heroi.contador_gelo = 3   # reinicia o ciclo
        print(pintar(f"{heroi.nome} recebeu {dano} e ficou paralisado devido ao frio...", Cores.CIANO))
        input("\nPressione ENTER para continuar...\n")
        return

    # Contagem regressiva
    heroi.contador_gelo -= 1

def eco_dos_mortos(heroi, boss):
    # Ativação (mesma estrutura da tempestade_Glacial)
    if "eco" not in boss.usadas and boss.vida <= boss.vidamax * 0.50:
        boss.usadas.add("eco")
        dialogo(f"\n{boss.nome}: Interessante...\nHá séculos ninguém era capaz de me ferir.")
        input("\nPressione ENTER para continuar...\n")
        dialogo(f"\n{boss.nome}: Mas isso não muda nada! O mundo continuará apodrecendo!\n")
        print(pintar("Os espíritos invocados irão te atacar de 3 em 3 turnos causando dano adicional de 10% do ataque dele e te deixando paralisado por 1 turno.", Cores.VERMELHO))
        input("\nPressione ENTER para continuar...\n")
        heroi.contador_gelo = 3
        boss.skill_stun = True      # Liga o aviso de paralisia da HUD
        return

    if "eco" not in boss.usadas:    # CORRIGIDO: os espíritos atacavam desde o turno 1, antes do boss invocar eles
        return

    # Turno do ataque dos espíritos
    if heroi.contador_gelo == 0:
        print(pintar("\nOs espiritos invocados atacam!", Cores.VERMELHO))
        dano = dano_no_heroi(heroi, boss.ataque * 0.10, ignora_defesa=True)     # CORRIGIDO: o dano saía quebrado (30.200000000000003)
        heroi.vida -= dano
        heroi.turnos_stun = 1
        heroi.contador_gelo = 3
        print(pintar(f"Você recebeu {dano} de dano dos espiritos e ficou paralisado", Cores.VERMELHO))
        input("\nPressione ENTER para continuar...\n")
        return

    # Contagem regressiva
    heroi.contador_gelo -= 1

def lamento_final(heroi, boss):
    if "lamento" not in boss.usadas and boss.vida <= boss.vidamax * 0.30:
        boss.usadas.add("lamento")      # CORRIGIDO: usava o habilidade_usada, que o eco_dos_mortos já tinha ligado aos 50%. Nunca acontecia
        print(pintar(f"\n{boss.nome}: Você não é nada", Cores.VERMELHO))
        print(pintar(f"{boss.nome} usou Lamento Final.", Cores.VERMELHO))
        cura = int(boss.vidamax * 0.35)
        boss.vida = cura
        print(pintar(f"\n{boss.nome} teve a vida recuperada para {cura}", Cores.VERMELHO))
        boss.ataque += 20
        print(pintar(f"\n{boss.nome} teve o ataque aumentado em 20", Cores.VERMELHO))
        input("\nPressione ENTER para continuar...\n")

def ultima_resistencia(heroi, boss):
    if "resistencia" not in boss.usadas and boss.vida <= boss.vidamax * 0.30:
        boss.usadas.add("resistencia")  # CORRIGIDO: sem isso ele voltava para 20% de vida TODO turno e ficava imortal
        print(pintar(f"\n{boss.nome}: Não!\nEu me recuso a desaparecer!\nSe o mundo deseja o caos...\nEntão eu me tornarei o próprio caos!", Cores.VERMELHO))
        print(pintar(f"{boss.nome} usou ULTIMA RESISTENCIA.", Cores.VERMELHO))
        cura = int(boss.vidamax * 0.20)
        boss.vida = boss.vida + cura    # Agora SOMA 20% (antes trocava a vida por 20%, e se ele estivesse com 29% a "cura" tirava vida)
        print(pintar(f"\n{boss.nome} recuperou {cura} de vida", Cores.VERMELHO))
        input("\nPressione ENTER para continuar...\n")
    # Ideia original: "cura de emergência de 20% do HP total e dobra seu ataque". A parte de dobrar o ataque ainda não foi feita

magias_do_boss = [  # nome, dano / Eram 95, 128 e 165. Como ignora a defesa, doía demais pra vida que o herói tem de verdade nessa parte
    ("BOLA DE FOGO", 45),
    ("RELAMPAGO ARCANO", 60),
    ("COMETA SOMBRIO", 75),
]

def copia_magias(heroi, boss):
    if random.randint(1, 10) >= 7:  # 40% de chance de não usar magia nesse turno
        print(pintar(f"\n{boss.nome} está carregando ataque mágico.", Cores.ROXO))      # Magia de boss em roxo
        input("\nPressione ENTER para continuar...")
        return

    nome, danobruto = random.choice(magias_do_boss)
    dano = dano_no_heroi(heroi, danobruto, ignora_defesa=True)     # Magia ignora a defesa, mas o Defender corta pela metade
    print(pintar(f"\n{boss.nome} usou magia {nome}", Cores.ROXO))
    input("\nPressione ENTER para continuar...")
    heroi.vida -= dano
    print(pintar(f"\nVocê recebeu {dano} de dano!", Cores.ROXO))
    input("\nPressione ENTER para continuar...")

def execuçao_sombria(heroi, boss):
    if "execucao" in boss.usadas:       # Só acontece uma vez por luta
        return

    if boss.vida <= boss.vidamax * 0.65 and "aviso1" not in boss.usadas:
        boss.usadas.add("aviso1")
        dialogo(f"{boss.nome}: Você acha que chegou até aqui por mérito próprio?")
        print(pintar(f"\n[ALERTA] {boss.nome} está carregando sua fúria!", Cores.VERMELHO))
        input("\nPressione ENTER para continuar...")

    if boss.vida <= boss.vidamax * 0.55 and "aviso2" not in boss.usadas:
        boss.usadas.add("aviso2")
        dialogo(f"{boss.nome}: Diga-me...\nQuantos monstros você matou para ser chamado de herói?")
        print(pintar(f"\n[ALERTA] {boss.nome} está com sua fúria completa!", Cores.VERMELHO))
        input("\nPressione ENTER para continuar...")

    # O golpe agora leva 1 turno para sair: no turno em que a vida passa de 40% ele AVISA, no turno seguinte ele BATE
    # Antes ele batia no mesmo turno em que o herói atacou, então era impossível usar o Defender contra ele
    if "preparando" in boss.usadas:
        boss.usadas.add("execucao")
        dano = dano_no_heroi(heroi, 225, ignora_defesa=True)    # CORRIGIDO: a conta estava invertida (heroi.defesa - 225) e dava 1 de dano
        print(pintar(f"\n{boss.nome} usou Habilidade EXECUÇÃO SOMBRIA", Cores.VERMELHO))
        input("\nPressione ENTER para continuar...")
        heroi.vida -= dano
        print(pintar(f"\nVocê recebeu {dano} de dano!", Cores.VERMELHO))
        input("\nPressione ENTER para continuar...")

    elif boss.vida <= boss.vidamax * 0.40:
        boss.usadas.add("preparando")
        print(pintar(f"\n[ALERTA][CUIDADO] {boss.nome} ergue a lâmina!", Cores.VERMELHO))
        print(pintar("A EXECUÇÃO SOMBRIA vem no próximo turno. Defenda-se!", Cores.VERMELHO))
        input("\nPressione ENTER para continuar...")

def adagas_sangrentas(heroi, boss):     # Mercenário: ideia do pessoal dos comentários
    if "adagas" not in boss.usadas and boss.vida <= boss.vidamax * 0.60:
        boss.usadas.add("adagas")
        boss.sangramento = 3
        dialogo(f"{boss.nome}: Vamos ver quanto tempo você aguenta sangrando.")
        print(pintar(f"\n[ALERTA] {boss.nome} lançou ADAGAS SANGRENTAS! Você vai sangrar por 3 turnos.", Cores.VERMELHO))
        input("\nPressione ENTER para continuar...")

    if boss.sangramento > 0:
        dano = max(1, int(heroi.vidamax * 0.06))        # 6% da vida máxima, assim dói igual em qualquer nível. Ignora defesa e Defender
        heroi.vida -= dano
        boss.sangramento -= 1
        print(pintar(f"\nO sangramento causou {dano} de dano. Turnos restantes: {boss.sangramento}", Cores.VERMELHO))
        input("\nPressione ENTER para continuar...")

def roubo_veloz(heroi, boss):       # Mercenário: rouba uma poção e bebe, se não tiver poção vira golpe crítico
    if "roubo" in boss.usadas or boss.vida > boss.vidamax * 0.40:
        return
    boss.usadas.add("roubo")

    pocao = next((item for item in heroi.inventario if item.tipo == "vida"), None)

    if pocao:
        curado = int(min(pocao.cura, boss.vidamax - boss.vida))
        boss.vida += curado
        heroi.removeritem(pocao)
        dialogo(f"{boss.nome} roubou sua {pocao.nome} e bebeu na sua frente!")
        print(f"{Cores.VERDE}{boss.nome} recuperou {curado} de HP!{Cores.RESET}")
    else:
        dialogo(f"{boss.nome} tentou te roubar, mas você não tinha nenhuma poção de vida...")
        dialogo("Então ele te acertou um golpe crítico!")
        dano = dano_no_heroi(heroi, heroi.vidamax * 0.20, ignora_defesa=True)
        heroi.vida -= dano
        print(pintar(f"Você recebeu {dano} de dano crítico!", Cores.VERMELHO))

    input("\nPressione ENTER para continuar...")

def maldicao_sombria(heroi, boss):      # Necromante: ideia do pessoal dos comentários
    # Dano da maldição que já está ativa
    if boss.maldicao_turnos > 0:
        dano = max(1, int(heroi.vidamax * 0.08))
        heroi.vida -= dano
        boss.maldicao_turnos -= 1
        print(pintar(f"\nA maldição causou {dano} de dano. Turnos restantes: {boss.maldicao_turnos}", Cores.ROXO))
        input("\nPressione ENTER para continuar...")

    # Espera a recarga ou lança de novo
    if boss.maldicao_recarga > 0:
        boss.maldicao_recarga -= 1
    elif boss.vida <= boss.vidamax * 0.60:
        dialogo(f"{boss.nome}: Que os mortos segurem o seu corpo.")
        print(pintar(f"\n[ALERTA] {boss.nome} lançou MALDIÇÃO! Você perde o próximo turno.", Cores.ROXO))
        heroi.turnos_stun = 1
        boss.maldicao_turnos = 2
        boss.maldicao_recarga = 4
        input("\nPressione ENTER para continuar...")


# ============================================================
# ZONA 1 — FLORESTA (Nv 1-4)
# Resistências leves: a área ensina a mecânica
# ============================================================
inimigos_floresta = [
    # nome, vida, ataque, ouro, xp, defesa (armadura), defesa_magica
    Inimigo("Goblin",         random.randint(85, 100),  random.randint(15, 19), random.randint(24, 32),  random.randint(16, 24)),                                   # Sem resistência
    Inimigo("Slime",          random.randint(95, 115),  random.randint(13, 17), random.randint(20, 28),  random.randint(14, 20), defesa=0.3),                        # Corpo gelatinoso amortece a espada
    Inimigo("Aranha Gigante", random.randint(90, 110),  random.randint(17, 21), random.randint(28, 36),  random.randint(20, 28), defesa_magica=0.2),
    Inimigo("Lobo Selvagem",  random.randint(105, 125), random.randint(19, 23), random.randint(32, 42),  random.randint(22, 30)),                                   # Sem resistência
    Inimigo("Urso Ancião",    random.randint(130, 150), random.randint(20, 24), random.randint(50, 65),  random.randint(35, 48), defesa=0.2),                        # Couro grosso
]

boss_floresta = [
    Boss("Rei Slime",
         random.randint(285, 295),  # era 370-380, a luta passava de 20 turnos e o herói morria antes
         random.randint(26, 30),    # era 34-42 (e antes 40-50). Primeiro chefe do jogo, tem que ser vencível no nível 4-5
         random.randint(70, 80),
         random.randint(50, 60),
         [slime_absorção],
         defesa=0.2,
         defesa_magica=0),

    Boss("Lobo Superior",
         random.randint(460, 470),
         random.randint(34, 40),    # era 36-44 (e antes 48-56). Ele ataca 2 vezes por turno em frenesi
         random.randint(70, 80),
         random.randint(45, 55),
         [frenesi_lobo],
         defesa=0,
         defesa_magica=0.2),
]

# ============================================================
# REBALANCEAMENTO DA CAVERNA ATÉ O FINAL
# O xplevel voltava para 40 toda vez que carregava o save, então o herói chegava no castelo no nível 40+ e passava por cima de tudo
# Com o bug corrigido os números foram refeitos para o nível de verdade: caverna 8-9, montanha 12-13, castelo 16-18, abismo 19-20
#                  ATAQUE ANTES   ATAQUE AGORA
# Golem              72-82          58-64
# Aranha Rainha      92-102         56-62
# Dragão de Gelo    140-150         82-90
# Ymir              158-168         82-90
# Rei do Caos       220-240        102-110
# Ultimo Rei        260-310        110-118
# ============================================================

# ============================================================
# ZONA 2 — CAVERNA (Nv 5-9)
# Área das carapaças: quase tudo aqui pede magia
# ============================================================
inimigos_caverna = [
    Inimigo("Rato das Profundezas", random.randint(190, 230), random.randint(30, 36), random.randint(40, 52),  random.randint(45, 60)),                                         # Sem resistência
    Inimigo("Besouro Blindado",     random.randint(240, 290), random.randint(34, 42), random.randint(52, 64), random.randint(55, 72), defesa=0.5),                              # Carapaça
    Inimigo("Slime de Pedra",       random.randint(215, 260), random.randint(32, 38), random.randint(46, 58), random.randint(50, 66), defesa=0.4, defesa_magica=0.1),
    Inimigo("Escorpião Gigante",    random.randint(225, 275), random.randint(38, 46), random.randint(54, 68), random.randint(60, 78), defesa=0.3, defesa_magica=0.1),
    Inimigo("Orc",                  random.randint(290, 350), random.randint(42, 52), random.randint(66, 84), random.randint(75, 95), defesa=0.1, defesa_magica=0.3),         # Amuletos tribais: pede espada
]

boss_caverna = [
    Boss("Golem Ancestral",
         random.randint(560, 570),
         random.randint(58, 64),
         random.randint(110, 120),    # Subiu um pouco, sem o bug do xplevel faltava ouro pra montar a build
         random.randint(110, 120),
         [golem_defesa, golem_defesa_magica],
         defesa=0.5,                # Era 0.6 (e antes 0.8), a luta passava de 40 turnos na espada. Abaixo de 40% de vida inverte (golem_defesa_magica)
         defesa_magica=0),

    Boss("Aranha Rainha das Profundezas",
         random.randint(640, 660),
         random.randint(56, 62),
         random.randint(130, 140),
         random.randint(120, 130),
         [casulo_sombrio, veneno_ancestral],
         defesa=0.1,
         defesa_magica=0.3),
]

# ============================================================
# ZONA 3 — MONTANHAS GELADAS (Nv 10-14)
# ============================================================
inimigos_montanhasgeladas = [
    Inimigo("Águia Gigante",    random.randint(340, 410), random.randint(52, 62), random.randint(80, 100), random.randint(100, 130), defesa_magica=0.3),              # Rápida demais para magia
    Inimigo("Espírito do Gelo", random.randint(370, 450), random.randint(56, 66), random.randint(90, 112), random.randint(115, 150), defesa=0.5),                     # Sem corpo: a espada atravessa
    Inimigo("Slime de Gelo",    random.randint(420, 510), random.randint(54, 64), random.randint(98, 122), random.randint(130, 170), defesa=0.3, defesa_magica=0.2),
    Inimigo("Líder Goblin",     random.randint(470, 580), random.randint(60, 70), random.randint(108, 135), random.randint(150, 195), defesa=0.3, defesa_magica=0.1),
    Inimigo("Líder Orc",        random.randint(540, 660), random.randint(64, 76), random.randint(125, 155), random.randint(175, 230), defesa=0.2, defesa_magica=0.4),
]

boss_montanhasgeladas = [
    Boss("Dragão de Gelo",
         random.randint(820, 860),
         random.randint(82, 90),
         random.randint(190, 200),
         random.randint(240, 250),
         [furia_dragão],
         defesa=0.35,                # Escamas
         defesa_magica=0.2),

    Boss("Ymir, o Gigante de Gelo",
         random.randint(1080, 1120),
         random.randint(82, 90),
         random.randint(220, 230),
         random.randint(250, 260),
         [tempestade_Glacial],
         defesa=0.2,
         defesa_magica=0.4),
]

# ============================================================
# ZONA 4 — CASTELO DO CAOS (Nv 15-18)
# Extremos: errar o tipo de ataque aqui custa caro
# ============================================================
inimigos_castelo = [
    Inimigo("Espectro do Castelo",  random.randint(430, 530), random.randint(80, 94), random.randint(115, 145), random.randint(190, 240), defesa=0.6),                        # Fantasma: use magia
    Inimigo("Bruxo do Caos",        random.randint(455, 560), random.randint(84, 98), random.randint(122, 152), random.randint(200, 255), defesa_magica=0.6),                 # Mago: use espada
    Inimigo("Cavaleiro Corrompido", random.randint(500, 620), random.randint(78, 92),  random.randint(130, 160), random.randint(215, 270), defesa=0.5, defesa_magica=0.1),
    Inimigo("Executor das Ruínas",  random.randint(630, 770), random.randint(88, 102), random.randint(155, 190), random.randint(255, 325), defesa=0.35, defesa_magica=0.15),
    Inimigo("Guardião do Caos",     random.randint(700, 850), random.randint(94, 108), random.randint(180, 222), random.randint(295, 375), defesa=0.2, defesa_magica=0.5),
]

boss_castelo_do_caos = [
    Boss(
        "Rei do Caos",
        random.randint(1380, 1460),
        random.randint(102, 110),
        random.randint(275, 280),
        random.randint(270, 280),
        [ultima_resistencia],
        defesa=0.3,
        defesa_magica=0.3
    ),
    Boss(
        "???",                       # boss especial (raid)
        random.randint(720, 800),
        random.randint(175, 210),
        random.randint(300, 400),     # Era 1500-1900, dava pra comprar a loja inteira antes do Rei do Caos / A vida também caiu, ela soma 250 no evento da Sombra
        random.randint(1300, 1700),
        [execuçao_sombria, copia_magias],
        defesa=0.25,
        defesa_magica=0.4            # Ele copia suas magias, então resiste a elas
    ),
]

# ============================================================
# ZONA 5 — ABISMO (Nv 19+)
# ============================================================
boss_abismo = [
    Boss(
        "Ultimo Rei",
        random.randint(1680, 1780),
        random.randint(110, 118),
        random.randint(4000, 5000),
        random.randint(3500, 4500),
        [lamento_final, eco_dos_mortos],
        defesa=0.35,
        defesa_magica=0.25
    ),
]

# ============================================================
# EXTRAS
# ============================================================
Bandido = [
    Inimigo("Bandido",
            random.randint(38, 48),
            random.randint(32, 38),
            random.randint(22, 32),
            random.randint(22, 30))
]

# Aparece depois de lutar 3 vezes com os bandidos. Vida, ataque e recompensa são calculados no evento, conforme o nível do herói
Mercenario = [
    Boss("Mercenário",
         random.randint(38, 48),
         random.randint(32, 38),
         random.randint(22, 32),
         random.randint(22, 30),
         [roubo_veloz, adagas_sangrentas]),
]

# Último inimigo da invasão da vila
Necromante = [
    Boss("Necromante",
         random.randint(1150, 1250),
         random.randint(104, 112),
         random.randint(500, 600),
         random.randint(1200, 1400),
         [maldicao_sombria],
         defesa=0.2,
         defesa_magica=0.3),
]

boss_yeti = Boss(
    "Ymir, o Gigante de Gelo",
    random.randint(1150, 1250),
    random.randint(84, 92),
    random.randint(300, 350),
    random.randint(450, 550),
    [tempestade_Glacial],
    defesa=0.2,
    defesa_magica=0.4
)
