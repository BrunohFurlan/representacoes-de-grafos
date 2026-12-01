grafo = {}

# Peso de cada aresta (usado pelo Dijkstra)
# Exemplo: pesos[("A", "B")] = 4
pesos = {}


def inserir_vertice(v):
    if v in grafo:
        print("Vertice ja existe!")
    else:
        grafo[v] = []
        print("Vertice inserido!")


def inserir_aresta(v1, v2, peso):
    if v1 not in grafo or v2 not in grafo:
        print("Vertice nao encontrado!")
    elif peso < 0:
        print("Peso negativo nao e permitido!")
    else:
        if v2 not in grafo[v1]:
            grafo[v1].append(v2)

        if v1 not in grafo[v2]:
            grafo[v2].append(v1)

        pesos[(v1, v2)] = peso
        pesos[(v2, v1)] = peso

        print("Aresta inserida!")


def remover_vertice(v):
    if v not in grafo:
        print("Vertice nao encontrado!")
    else:
        for vertice in grafo:
            if v in grafo[vertice]:
                grafo[vertice].remove(v)
                pesos.pop((vertice, v), None)
                pesos.pop((v, vertice), None)

        del grafo[v]

        print("Vertice removido!")


def remover_aresta(v1, v2):
    if v1 not in grafo or v2 not in grafo:
        print("Vertice nao encontrado!")
    else:
        if v2 in grafo[v1]:
            grafo[v1].remove(v2)

        if v1 in grafo[v2]:
            grafo[v2].remove(v1)

        pesos.pop((v1, v2), None)
        pesos.pop((v2, v1), None)

        print("Aresta removida!")


def calcular_grau():
    for vertice in grafo:
        grau = len(grafo[vertice])

        if vertice in grafo[vertice]:
            grau += 1

        print(vertice, ":", grau)


def listar_vizinhos_vertice(v):
    if v not in grafo:
        print("Vertice nao encontrado!")
    else:
        print("Vizinhos de", v, ":", grafo[v])


def verificar_aresta(v1, v2):
    if v1 not in grafo or v2 not in grafo:
        print("Vertice nao encontrado!")
    else:
        if v2 in grafo[v1]:
            print("Existe aresta!")
        else:
            print("Nao existe aresta!")


def verificar_percurso(percurso):
    possivel = True

    for i in range(len(percurso) - 1):
        v1 = percurso[i]
        v2 = percurso[i + 1]

        if v1 not in grafo or v2 not in grafo:
            possivel = False
            break

        if v2 not in grafo[v1]:
            possivel = False
            break

    if possivel:
        print("Percurso possivel!")
    else:
        print("Percurso impossivel!")


def mostrar_grafo():
    for vertice in grafo:
        vizinhos = []
        for vizinho in grafo[vertice]:
            vizinhos.append(vizinho + "(" + str(pesos[(vertice, vizinho)]) + ")")
        print(vertice, ":", vizinhos)


# ===================== DIJKSTRA =====================

def dijkstra(origem):
    infinito = float("inf")

    distancias = {}
    anteriores = {}
    visitados = []

    # 1) Toda distancia comeca como infinito, menos a da origem
    for vertice in grafo:
        distancias[vertice] = infinito
        anteriores[vertice] = None
    distancias[origem] = 0

    # 2) Repete ate visitar todos os vertices
    while len(visitados) < len(grafo):

        # 2.1) Escolhe o vertice nao visitado com a menor distancia
        atual = None
        for vertice in grafo:
            if vertice not in visitados:
                if atual is None or distancias[vertice] < distancias[atual]:
                    atual = vertice

        # Se a menor distancia e infinito, o resto e inalcancavel
        if distancias[atual] == infinito:
            break

        visitados.append(atual)

        # 2.2) Relaxamento: tenta melhorar a distancia dos vizinhos
        for vizinho in grafo[atual]:
            nova_distancia = distancias[atual] + pesos[(atual, vizinho)]

            if nova_distancia < distancias[vizinho]:
                distancias[vizinho] = nova_distancia
                anteriores[vizinho] = atual

    return distancias, anteriores


def montar_caminho(anteriores, destino):
    # Volta do destino ate a origem e depois inverte
    caminho = []
    atual = destino

    while atual is not None:
        caminho.append(atual)
        atual = anteriores[atual]

    caminho.reverse()
    return caminho


def mostrar_distancias(origem):
    if origem not in grafo:
        print("Vertice nao encontrado!")
    else:
        distancias, anteriores = dijkstra(origem)

        print("Menores distancias a partir de", origem, ":")
        for vertice in grafo:
            if distancias[vertice] == float("inf"):
                print(vertice, ": inalcancavel")
            else:
                caminho = montar_caminho(anteriores, vertice)
                print(vertice, ": custo", distancias[vertice], "| caminho:", " -> ".join(caminho))


def menor_caminho(origem, destino):
    if origem not in grafo or destino not in grafo:
        print("Vertice nao encontrado!")
    else:
        distancias, anteriores = dijkstra(origem)

        if distancias[destino] == float("inf"):
            print("Nao existe caminho entre", origem, "e", destino)
        else:
            caminho = montar_caminho(anteriores, destino)
            print("Menor caminho:", " -> ".join(caminho))
            print("Custo total:", distancias[destino])


while True:
    print("\n===== LISTA DE ADJACENCIA =====")
    print("1 - Inserir vertice")
    print("2 - Remover vertice")
    print("3 - Inserir aresta")
    print("4 - Remover aresta")
    print("5 - Calcular grau dos vertices")
    print("6 - Verificar aresta")
    print("7 - Listar vizinhos")
    print("8 - Verificar percurso")
    print("9 - Mostrar grafo")
    print("10 - Dijkstra: menores distancias a partir de um vertice")
    print("11 - Dijkstra: menor caminho entre dois vertices")
    print("0 - Sair")

    opcao = input("Escolha uma opcao: ")

    if opcao == "1":
        v = input("Digite o vertice: ")
        inserir_vertice(v)

    elif opcao == "2":
        v = input("Digite o vertice: ")
        remover_vertice(v)

    elif opcao == "3":
        v1 = input("Digite o primeiro vertice: ")
        v2 = input("Digite o segundo vertice: ")
        peso = int(input("Digite o peso da aresta: "))
        inserir_aresta(v1, v2, peso)

    elif opcao == "4":
        v1 = input("Digite o primeiro vertice: ")
        v2 = input("Digite o segundo vertice: ")
        remover_aresta(v1, v2)

    elif opcao == "5":
        calcular_grau()

    elif opcao == "6":
        v1 = input("Digite o primeiro vertice: ")
        v2 = input("Digite o segundo vertice: ")
        verificar_aresta(v1, v2)

    elif opcao == "7":
        v = input("Digite o vertice: ")
        listar_vizinhos_vertice(v)

    elif opcao == "8":
        percurso = input("Digite o percurso separado por espaco: ")
        percurso = percurso.split()
        verificar_percurso(percurso)

    elif opcao == "9":
        mostrar_grafo()

    elif opcao == "10":
        origem = input("Digite o vertice de origem: ")
        mostrar_distancias(origem)

    elif opcao == "11":
        origem = input("Digite o vertice de origem: ")
        destino = input("Digite o vertice de destino: ")
        menor_caminho(origem, destino)

    elif opcao == "0":
        print("Saindo...")
        break

    else:
        print("Opcao invalida!")
