vertices = []
matriz = []


def inserir_vertice(v):
    if v in vertices:
        print("Vertice ja existe!")
    else:
        vertices.append(v)

        for linha in matriz:
            linha.append(0)

        matriz.append([0] * len(vertices))

        print("Vertice inserido!")


def remover_vertice(v):
    if v not in vertices:
        print("Vertice nao encontrado!")
    else:
        indice = vertices.index(v)

        vertices.pop(indice)
        matriz.pop(indice)

        for linha in matriz:
            linha.pop(indice)

        print("Vertice removido!")


def inserir_aresta(v1, v2):
    if v1 not in vertices or v2 not in vertices:
        print("Vertice nao encontrado!")
    else:
        i = vertices.index(v1)
        j = vertices.index(v2)

        matriz[i][j] = 1
        matriz[j][i] = 1

        print("Aresta inserida!")


def remover_aresta(v1, v2):
    if v1 not in vertices or v2 not in vertices:
        print("Vertice nao encontrado!")
    else:
        i = vertices.index(v1)
        j = vertices.index(v2)

        matriz[i][j] = 0
        matriz[j][i] = 0

        print("Aresta removida!")


def calcular_grau():
    for i in range(len(vertices)):
        grau = sum(matriz[i])
        print(vertices[i], ":", grau)


def verificar_aresta(v1, v2):
    if v1 not in vertices or v2 not in vertices:
        print("Vertice nao encontrado!")
    else:
        i = vertices.index(v1)
        j = vertices.index(v2)

        if matriz[i][j] == 1:
            print("Existe aresta!")
        else:
            print("Nao existe aresta!")


def listar_vizinhos(v):
    if v not in vertices:
        print("Vertice nao encontrado!")
    else:
        i = vertices.index(v)

        print("Vizinhos de", v, ":")

        for j in range(len(vertices)):
            if matriz[i][j] == 1:
                print(vertices[j])


def verificar_percurso(percurso):
    possivel = True

    for i in range(len(percurso) - 1):
        v1 = percurso[i]
        v2 = percurso[i + 1]

        if v1 not in vertices or v2 not in vertices:
            possivel = False
            break

        a = vertices.index(v1)
        b = vertices.index(v2)

        if matriz[a][b] == 0:
            possivel = False
            break

    if possivel:
        print("Percurso possivel!")
    else:
        print("Percurso impossivel!")


def mostrar_matriz():
    print("  ", vertices)

    for i in range(len(vertices)):
        print(vertices[i], matriz[i])


while True:
    print("\n===== MATRIZ DE ADJACENCIA =====")
    print("1 - Inserir vertice")
    print("2 - Remover vertice")
    print("3 - Inserir aresta")
    print("4 - Remover aresta")
    print("5 - Calcular grau dos vertices")
    print("6 - Verificar aresta")
    print("7 - Listar vizinhos")
    print("8 - Verificar percurso")
    print("9 - Mostrar matriz")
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
        listar_vizinhos(v)

    elif opcao == "8":
        percurso = input("Digite o percurso separado por espaco: ")
        percurso = percurso.split()
        verificar_percurso(percurso)

    elif opcao == "9":
        mostrar_matriz()

    elif opcao == "0":
        print("Saindo...")
        break

    else:
        print("Opcao invalida!")
