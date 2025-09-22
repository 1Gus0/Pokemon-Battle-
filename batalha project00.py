
import sys
import random
import time
from traceback import print_tb


def escrever(texto, velocidade=0.009):
    for letra in texto:
        sys.stdout.write(letra)
        sys.stdout.flush()
        time.sleep(velocidade)
    print()
Tipos = {

    'Fogo': {'Fraquezas': ['Agua','Terra','Pedra'],   'Vantagens': ['Grama','Gelo','Inseto','Aço']},
    'Agua' : {'Fraquezas' : [ 'Eletrico','Grama'],  'Vantagens': ['Fogo', 'Terra', 'Pedra']},
    'Grama' : {'Fraquezas': ['Fogo','Gelo','Voador','Venenoso,Inseto'], 'Vantagens': ['Agua','Terra','Pedra']},
    'Eletrico':{'Fraquezas': ['Terra'], 'Vantagens': ['Agua','Voador']},
     'Pedra': {'Fraquezas': ['Agua','Grama','Terra','Pedra' ,'Lutador','Aço'], 'Vantagens': ['Fogo','Gelo','Voador','Inseto']},
    'Terra': {'Fraquezas': [ 'Agua', 'Gelo', 'Grama'],   'Vantagens': ['Fogo','Eletrico','Venenoso','Aço']},
    'Voador': {'Fraquezas': ['Eletrico','Gelo','Pedra'], 'Vantagens': ['Grama','Lutador','Inseto']},
    'Lutador': {'Fraquezas': ['Voador','Psiquico','Fada'], 'Vantagens': ['Gelo','Pedra','Aço','Normal','Sombrio']},
    'Psiquico':{'Fraquezas': ['Inseto','Sombrio','Fantasma'], 'Vantagens': ['Lutador','Venenoso']},
    'Venenoso':{'Fraquezas': ['Terra','Psiquico'],        'Vantagens': ['Grama','Fada']},
    'Fantasma': {'Fraquezas': ['Fantasma',' Sombrio'],        'Vantagens': ['Psiquico','Fantasma'] },
'Inseto': {
'Fraquezas': ['Fogo','Voador','Pedra'],    'Vantagens': ['Psiquico','Grama','Sombrio']},

'Sombrio': {'Fraquezas': ['Lutador','Inseto','Fada'],    'Vantagens': ['Psiquico','Fantasma']},
'Gelo': {'Fraquezas': ['Fogo','Lutador','Pedra','Aço'],    'Vantagens': ['Grama','Terra','Voador','Dragão']},
'Dragão': {'Fraquezas': ['Fada','Gelo','Dragão'],     'Vantagens': ['Dragão']},
'Fada': {'Fraquezas': ['Venenoso','Aço'],    'Vantagens': ['Lutador','Dragão','Sombrio']},
    'Aço': {'Fraquezas': ['Fogo','Lutador','Terra'],        'Vantagens': ['Gelo','Pedra','Fada']},
    'Normal': {'Fraquezas' : ['Lutador'],         'Vantagens' : []}
}
Imunidade = {
    'Terra': ['Eletrico'],
    'Fada': ['Dragão'],
    'Fantasma': ['Normal','Lutador'],
    'Normal': ['Fantasma'],
    'Aço': ['Venenoso'],
    'Sombrio': ['Psiquico'],
    'Voador': ['Terra'],
}
def resultado_de_ataque(atacante,defensor):
    if atacante in Imunidade.get(defensor, []):
        return 0.0
    if defensor in Tipos[atacante]['Fraquezas']:
        return  2.0
    if defensor in Tipos[atacante]['Vantagens']:
        return 0.5
    else:
        return 1.0
def barra_vida(pokemon):
    total_quadros = 20
    hp_atual = pokemon ['Hp']
    hp_total = pokemon['Hp_max']
    preenchido = int((hp_atual / hp_total) * total_quadros)
    barra = '█' * preenchido + '-' * (total_quadros - preenchido)
    porcentagem = hp_atual / hp_total
    if porcentagem > 0.5:
        cor = "\033[92m"
    elif porcentagem > 0.2:
        cor = "\033[93m"
    else:
        cor = "\033[91m"

    reset = "\033[0m"
    barra =  '█' * preenchido + '-' * (total_quadros - preenchido)
    status_txt = f" [{pokemon['status']}]" if pokemon['status'] else ""
    escrever(f"{pokemon['nome']:<10} {cor}[{barra}]{reset} {hp_atual}/{hp_total} HP{status_txt}")

bulbasaur = {
    'nome': 'Bulbasaur',
    'Tipo': 'Grama',
    'Hp': 55,
     'Hp_max': 55,
    'Golpes': [
        {'nome': 'Vine Whipe', 'dano':40, 'precisao': 100, 'efeito':None, 'chance_efeito': 0},
        {'nome': 'razor leaf', 'dano': 55, 'precisao': 80, 'efeito': None, 'chance_efeito': 0},

    ],
    'status': None

}
squirtle= {
    'nome': 'Squirtle',
    'Tipo': 'Agua',
    'Hp': 55,
     'Hp_max': 55,
    'Golpes': [
        {'nome': 'Water Pulse', 'dano':60, 'precisao': 80, 'efeito':None, 'chance_efeito': 0},
        {'nome': 'Agua Tail ', 'dano': 70, 'precisao': 70, 'efeito': None, 'chance_efeito': 0},
    ],
    'status': None
}


pikachu = {
    'nome':'Pikachu',
    'Tipo': 'Eletrico',
    'Hp':60,
    'Hp_max':60,
    'Golpes': [
        {'nome': 'Choque do Trovão', 'dano': 40, 'precisao': 90, 'efeito':'paralisado', 'chance_efeito': 40},
        {'nome': 'Cauda de ferro', 'dano': 70, 'precisao': 45, 'efeito':None, 'chance_efeito': 0},

    ],
    'status': None
}
charmander = {
'nome':'Charmander',
    'Tipo': 'Fogo',
    'Hp':50,
    'Hp_max':50,
    'Golpes': [
       {'nome': 'Brasas', 'dano': 45, 'precisao': 90, 'efeito':'queimado', 'chance_efeito': 40},
        {'nome': 'Arranhao', 'dano': 40, 'precisao': 90, 'efeito':None, 'chance_efeito': 0},
    ],
    'status': None
}
def atacar (atacante,defensor,golpe):
    chance = random.randint(1,100)
    if chance > golpe['precisao']:
        escrever (f"{atacante['nome']} errou o ataque...")
        return
    mult = resultado_de_ataque(atacante['Tipo'], defensor['Tipo'])
    dano = int(golpe[['dano'] * mult])

    chance_critico = random.randint(1,100)
    if chance_critico <= 10:
        dano = int (dano * 1.5)
        escrever('Um golpe crítico!')

        defensor['Hp'] -= dano
        escrever(f"{atacnate['nome']}! Dano causado: {dano}")

        if mult == 2.0:
            escrever('É super efetivo!')
        elif mult == 0.5:
            escrever('Não é muito efetivo...')
        elif mult == 0.0:
            escrever('Não surtiu efeito!')
        if golpe['efeito'] and defensor['status'] is None:
            defensor['status'] = golpe['Efeito']
            escrever (f"{defensor['nome']} foi {golpe['efeito'].lower()}!")


time_jogador = [pikachu,bulbasaur]
time_cpu = [charmander, squirtle]
ativo_jogador = time_jogador[0]
ativo_cpu = time_cpu[0]
escrever('Batalha Iniciada!!!')
while True:
    vivos = []
    barra_vida(ativo_jogador)
    barra_vida(ativo_cpu)
    print('escolha sua ação:')
    for i, golpe in enumerate(ativo_jogador['Golpes']):
        print(f'{i+1}. {golpe["nome"]} - {golpe["dano"]}'),
    print(f"{len(ativo_jogador['Golpes'])+1}. Trocar de Pokemon")
    escolha = int(input('Digite o numero do golpe '))

    if escolha == len(ativo_jogador['Golpes'])+1:
        print("\nEscolha seu Pokemon")
        for i, poke in enumerate(time_jogador):
            if poke['Hp'] > 0 and poke != ativo_jogador:
                print(f"{i+1}. {poke['nome']} - {poke['Hp']}. {poke['Hp']}/{poke['Hp_max']} HP)")
                troca = int(input('Digite um numero')) - 1
                if time_jogador[troca]['Hp'] > 0:
                    ativo_jogador = time_jogador[troca]
                    escrever (f"\nVai, {ativo_jogador['nome']}!")
    else:
       golpe = ativo_jogador['Golpes'][escolha-1]
       if random.randint(1,100) <= golpe['precisao']:
           ativo_cpu['Hp'] -= golpe['dano']
           escrever(f"{ativo_jogador['nome']} usou {golpe['nome']}! Dano causado: {golpe['dano']}")
       else:
           escrever(f"{ativo_jogador['nome']} errou o ataque...")
           if ativo_cpu['Hp'] <= 0:
                escrever(f"{ativo_cpu['nome']} desmaiou!")
                vivos = [p for p in time_cpu if p['Hp'] > 0]
                if vivos:
                    ativo_cpu = vivos[0]
                    escrever(f"O adversario mandou {ativo_cpu['nome']}!")
                else:
                    escrever('vocé venceu a batalha!')
                    break
    golpe_cpu =  random.choice(ativo_cpu['Golpes'])
    if random.randint(1,100) <= golpe_cpu['precisao']:
        ativo_jogador['Hp'] -= golpe_cpu['dano']
        escrever(f"{ativo_cpu['nome']} usou {golpe_cpu['nome']}! Dano causado: {golpe_cpu['dano']}")
    else:
        escrever(f"{ativo_cpu['nome']} errou o ataque...")

    if ativo_jogador['Hp'] <= 0:
         escrever(f"{ativo_jogador['nome']} desmaiou!")
         vivos = [p for p in time_jogador if p['Hp'] > 0]
         if vivos:
             print("\nEscolha um pokemon para continuar:")
         for i, poke in enumerate(vivos):
             print(f"{i+1}. {poke['nome']} ({poke['Hp']}/{poke['Hp_max']} HP)")
             escolha_troca = int(input()) - 1
             ativo_jogador = vivos[escolha_troca]
             escrever(f"\nVai,{ativo_jogador['nome']}!")
         else:
            escrever("voce perdeu a batalha!")
            break

    if ativo_cpu['Hp'] <= 0:
        escrever(f"{ativo_cpu['nome']} desmaiou!")
        vivos = [p for p in time_cpu if p['Hp'] > 0]
        if vivos:
            ativo_cpu = vivos[0]
            escrever(f"O adversario mandou {ativo_cpu['nome']}!")
        else:
            escrever("voce perdeu a batalha!")
            break









