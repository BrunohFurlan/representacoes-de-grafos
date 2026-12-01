grafo = {}


def inserir_vertice(v):
    if v in grafo:
        print("Vertice ja existe!")
    else:
        grafo[v] = []
        print("Vertice inserido!")


def inserir_aresta(v1, v2):
    if v1 not in grafo or v2 not in grafo:
        print("Vertice nao encontrado!")
    else:
        if v2 not in grafo[v1]:
            grafo[v1].append(v2)

        if v1 not in grafo[v2]:
            grafo[v2].append(v1)

        print("Aresta inserida!")


def remover_vertice(v):
    if v not in grafo:
        print("Vertice nao encontrado!")
    else:
        for vertice in grafo:
            if v in grafo[vertice]:
                grafo[vertice].remove(v)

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
        print(vertice, ":", grafo[vertice])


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
        inserir_aresta(v1, v2)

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

    elif opcao == "0":
        print("Saindo...")
        break

    else:
        print("Opcao invalida!")
