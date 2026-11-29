from mapa import mapa_romenia, heuristica_bucareste

# Passo 2
print(f'Quantidade de cidades no mapa: {len(mapa_romenia)}')
print(f'Quantidade de valores de h(n): {len(heuristica_bucareste)}')

# Passo 3 
vizinhos_arad = mapa_romenia['Arad']
vizinhos_drobeta = mapa_romenia['Drobeta']
vizinhos_vaslui = mapa_romenia['Vaslui']
print()
print(f'Vizinhos de Arad: {vizinhos_arad}')
print(f'Tipo do valor: {type(vizinhos_arad)}')
print()
print(f'Vizinhos de Drobeta: {vizinhos_drobeta}')
print(f'Tipo do valor: {type(vizinhos_drobeta)}')
print()
print(f'Vizinhos de Vaslui: {vizinhos_vaslui}')
print(f'Tipo do valor: {type(vizinhos_vaslui)}')

# Passo 4
primeira = vizinhos_arad[0]
print()
print(f'Primeira estrada que sai de Arad: {primeira}')
print(f'    posição [0] -> cidade vizinha: {primeira[0]}')
print(f'    posição [1] -> custo em km   : {primeira[1]}')
primeira = vizinhos_drobeta[0]
print()
print(f'Primeira estrada que sai de Drobeta: {primeira}')
print(f'    posição [0] -> cidade vizinha: {primeira[0]}')
print(f'    posição [1] -> custo em km   : {primeira[1]}')
primeira = vizinhos_vaslui[0]
print()
print(f'Primeira estrada que sai de Vaslui: {primeira}')
print(f'    posição [0] -> cidade vizinha: {primeira[0]}')
print(f'    posição [1] -> custo em km   : {primeira[1]}')

# Passo 5 
print()
print("Estradas que saem de Drobeta:")
for vizinho, custo in mapa_romenia['Drobeta']:
    print(f" Arad -> {vizinho} = {custo}km")

print("Estradas que saem de Vaslui:")
for vizinho, custo in mapa_romenia['Vaslui']:
    print(f" Arad -> {vizinho} = {custo}km")

print()
print("Estradas que saem de Arad:")
for vizinho, custo in mapa_romenia['Arad']:
    print(f" Arad -> {vizinho} = {custo}km")

# Passo 6 
print()
print('Numero de estradas de cada cidade:')
for cidade in mapa_romenia:
    quantidade = len(mapa_romenia[cidade])
    print(f' {cidade:<15} {quantidade} estrada(s)')

# Passo 7
print()
print(f'h(Arad) = {heuristica_bucareste['Arad']} km em linha reta até Bucareste')
print('Para cada vizinho de Arad: custo da estrada e h(vizinho)')
for vizinho, custo in mapa_romenia['Arad']:
    h = heuristica_bucareste[vizinho]
    print(f' {vizinho:<10} estrada = {custo:>3} km  h = {h:>3} km')

## ----------------------------------------------------------------------------
# Desafios
# 1 Cidades com uma estrada apenas
print()
print('Cidades com apenas 1 estrada')
for cidade in mapa_romenia:
    quantidade = len(mapa_romenia[cidade])
    if(quantidade == 1):
        print(f'Cidade: {cidade}')

# 2 Cidades com o h(n) menor do que 200km
print()
print('Cidades com o h(n) menor do que 200')
for cidade in heuristica_bucareste:
    if heuristica_bucareste[cidade] < 200:
        print(cidade)


# Estrada mais longa do mapa
print()
print('Estrada mais longa do mapa')
maior_estrada = {'cidade': None, 'distancia': 0}
for cidade, vizinhos in mapa_romenia.items():
    for vizinho, distancia in vizinhos:
        if distancia > maior_estrada['distancia']:
            maior_estrada['distancia'] = distancia
            maior_estrada['cidade'] = cidade

print(maior_estrada)