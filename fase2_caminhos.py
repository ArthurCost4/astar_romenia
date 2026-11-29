from mapa import mapa_romenia, heuristica_bucareste

def custo_da_estrada(origem, destino):
    'devolve os km da estrada de origem -> destino, ou None se ela não existe.'
    for vizinho, custo in mapa_romenia[origem]:
        if vizinho == destino:
            return custo
    return None

def custo_do_caminho(caminho):
    'Recene uma lista de cidades e devolve a soma das estradas, em km.'
    total = 0
    for i in range(len(caminho) - 1):
        total = total + custo_da_estrada(caminho[i], caminho[i + 1])
    return total

print(f'Arad -> Sibiu custa {custo_da_estrada('Arad', 'Sibiu')} km')
print(f'Timisoara -> Lugoj custa {custo_da_estrada('Timisoara', 'Lugoj')} km')
print(f'Drobeta -> Lugoj custa {custo_da_estrada('Drobeta', 'Lugoj')} km')
print(f'Drobeta -> Craiova custa {custo_da_estrada('Drobeta', 'Craiova')} km')

print(f'Arad -> Bucharest custa {custo_da_estrada('Arad', 'Bucharest')} (Não existe estrada diretamente)')

por_fagaras = ['Arad', 'Sibiu', 'Fagaras', 'Bucharest']
por_pitesti = ['Arad', 'Sibiu', 'Rimnicu Vilcea', 'Pitesti', 'Bucharest']
por_urziceni = ['Neamt', 'Iasi', 'Vaslui','Urziceni', 'Bucharest']
por_giurgiu = ['Giurgiu', 'Bucharest']
print(range(len(por_fagaras)))
print()
print('Caminho por Fagaras:', ' -> '.join(por_fagaras))
print('     custo =', custo_do_caminho(por_fagaras), 'Km')
print('Caminho por Pitesti:', ' -> '.join(por_pitesti))
print(' custo =', custo_do_caminho(por_pitesti), 'km')
print('Caminho por Urziceni:', ' -> '.join(por_urziceni))
print(' custo =', custo_do_caminho(por_urziceni), 'km')
print('Caminho por Giurigu:', ' -> '.join(por_giurgiu))
print(' custo =', custo_do_caminho(por_giurgiu), 'km')

def mostrar_g_h_f(caminho):
    'Para cada cidade do caminho imprime g (já andado), h (falta) e f = g + h.'
    print(f'    {"cidade":<15} {"g(h)":>5} {"h(n)":>5} {"f(n)":>5}')
    for i in range(len(caminho)):
        cidade = caminho[i]
        g = custo_do_caminho(caminho[:i + 1])
        h = heuristica_bucareste[cidade]
        f = g + h
        print(f'    {cidade:<15} {g:>5} {h:>5} {f:>5}')

print()
print('Valores ao longo do caminho por Fagaras:')
mostrar_g_h_f(por_fagaras)
print()
print('Valores ao longo do caminho por Pitesti:')
mostrar_g_h_f(por_pitesti)
print('Valores ao longo do caminho por Urziceni:')
mostrar_g_h_f(por_urziceni)
print('Valores ao longo do caminho por Giurgiu:')
mostrar_g_h_f(por_giurgiu)


# ------------------------------- DESAFIOS -----------------
# Desafio 1 Custo do seguinte caminho
por_pitesti = ['Arad', 'Timisoara', 'Lugoj', 'Mehadia', 'Drobeta', 'Craiova', 'Pitesti', 'Bucharest']
print('Caminho por Pitesti: ', ' -> '.join(por_pitesti))
print('     custo =', custo_do_caminho(por_pitesti), 'Km')


# Desafio 2 Chame mostrar_g_h_f para esse caminho. Em que cidade o f passa de 418?
print('Valores ao longo do caminho por Pitesti:')
mostrar_g_h_f(por_pitesti)
# R: em Timisoara