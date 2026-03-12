import random
import time
import sys
import json
import os

# --- MOTOR DE INTERFACE ---
def limpar(): os.system('cls' if os.name == 'nt' else 'clear')

def narrar(texto, velocidade=0.03):
    for char in texto:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(velocidade)
    print("\n")

def rolar_d20(mod=0, dificuldade=12):
    rolagem = random.randint(1, 20)
    total = rolagem + mod
    print(f"🎲 Dado: {rolagem} + Mod: {mod} = {total} (Dif: {dificuldade})")
    return total >= dificuldade, rolagem

# --- SISTEMA DE PERSONAGEM ---
class Player:
    def __init__(self, nome, raca, classe):
        self.nome = nome
        self.raca = raca
        self.classe = classe
        self.lvl = 1
        self.exp = 0
        self.hp_max = 100
        self.hp_atual = 100
        self.forca = 10
        self.inteligencia = 10
        self.agilidade = 10
        self.inventario = ["Poção de Vida"]

    def gain_exp(self, qtd):
        self.exp += qtd
        narrar(f"✨ Você ganhou {qtd} de EXP!")
        if self.exp >= self.lvl * 100:
            self.lvl += 1
            self.hp_max += 20
            self.hp_atual = self.hp_max
            self.forca += 2
            narrar(f"🎊 LEVEL UP! Você agora está no nível {self.lvl}!")

    def salvar(self):
        dados = self.__dict__
        with open("savegame.json", "w") as f:
            json.dump(dados, f)
        narrar("💾 Progresso salvo com sucesso!")

# --- O MUNDO E AS MASMORRAS ---
class Dungeon:
    def __init__(self, nome, historia, dificuldade):
        self.nome = nome
        self.historia = historia
        self.dificuldade = dificuldade

    def jogar(self, player):
        limpar()
        narrar(f"🏰 ENTRANDO NA MASMORRA: {self.nome}")
        narrar(self.historia)
        
        # Evento 1: Encontro
        narrar("Nas sombras, um Tiefling Corrompido bloqueia seu caminho!")
        sucesso, d = rolar_d20(player.forca // 5, 13)
        
        if sucesso:
            narrar("⚔️ Com um golpe magistral, você derrota o inimigo!")
            player.gain_exp(50)
        else:
            dano = 20 + self.dificuldade
            player.hp_atual -= dano
            narrar(f"🩸 O inimigo te feriu! Você perdeu {dano} de HP.")

        input("\nPressione Enter para continuar...")

# --- MENU PRINCIPAL ---
def menu():
    limpar()
    print("==================================")
    print("   HYBRID CHRONICLES: THE GAME   ")
    print("==================================")
    
    if os.path.exists("savegame.json"):
        print("[1] Continuar Jornada")
    else:
        print("[1] Nova Jornada")
    print("[2] Sair")
    
    op = input("> ")
    if op == "1":
        # Aqui você criaria a lógica de carregar ou criar novo
        p = Player("Herói", "Nephilim", "Paladino")
        start_game(p)
    else:
        sys.exit()

def start_game(player):
    # Aqui a história vai acontecendo
    masmorra1 = Dungeon(
        "Abismo das Almas", 
        "Um local onde anjos caídos e demônios celestiais lutam eternamente.", 
        dificuldade=2
    )
    
    while player.hp_atual > 0:
        limpar()
        print(f"Nome: {player.nome} | HP: {player.hp_atual}/{player.hp_max} | LVL: {player.lvl}")
        print("\nEscolha seu destino:")
        print("1. Explorar Masmorra\n2. Descansar\n3. Salvar e Sair")
        
        escolha = input("> ")
        if escolha == "1":
            masmorra1.jogar(player)
        elif escolha == "2":
            player.hp_atual = player.hp_max
            narrar("💤 Você descansou e recuperou suas forças.")
        elif escolha == "3":
            player.salvar()
            break

if __name__ == "__main__":
    menu()
