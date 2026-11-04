vertices = []
arestas = []


def existe_aresta(v1, v2):
    if [v1, v2] in arestas or [v2, v1] in arestas:
        return True
    else:
        return False


def inserir_vertice(v):
    if v in vertices:
        print("Vertice ja existe!")
    else:
        vertices.append(v)
        print("Vertice inserido!")


def remover_vertice(v):
    if v not in vertices:
        print("Vertice nao encontrado!")
    else:
        vertices.remove(v)

        i = 0
        while i < len(arestas):
            if arestas[i][0] == v or arestas[i][1] == v:
                arestas.pop(i)
            else:
                i += 1

        print("Vertice removido!")


def inserir_aresta(v1, v2):
    if v1 not in vertices or v2 not in vertices:
        print("Vertice nao encontrado!")
    else:
        if not existe_aresta(v1, v2):
            arestas.append([v1, v2])

        print("Aresta inserida!")


def remover_aresta(v1, v2):
    if v1 not in vertices or v2 not in vertices:
        print("Vertice nao encontrado!")
    else:
        if [v1, v2] in arestas:
            arestas.remove([v1, v2])

        if [v2, v1] in arestas:
            arestas.remove([v2, v1])

        print("Aresta removida!")


def calcular_grau():
    for vertice in vertices:
        grau = 0

        for aresta in arestas:
            if aresta[0] == vertice:
                grau += 1

            if aresta[1] == vertice:
                grau += 1

        print(vertice, ":", grau)


def verificar_aresta(v1, v2):
    if v1 not in vertices or v2 not in vertices:
        print("Vertice nao encontrado!")
    else:
        if existe_aresta(v1, v2):
            print("Existe aresta!")
        else:
            print("Nao existe aresta!")


def listar_vizinhos(v):
    if v not in vertices:
        print("Vertice nao encontrado!")
    else:
        vizinhos = []

        for aresta in arestas:
            if aresta[0] == v:
                vizinhos.append(aresta[1])
            elif aresta[1] == v:
                vizinhos.append(aresta[0])

        print("Vizinhos de", v, ":", vizinhos)


def verificar_percurso(percurso):
    possivel = True

    for i in range(len(percurso) - 1):
        v1 = percurso[i]
        v2 = percurso[i + 1]

        if v1 not in vertices or v2 not in vertices:
            possivel = False
            break

        if not existe_aresta(v1, v2):
            possivel = False
            break

    if possivel:
        print("Percurso possivel!")
    else:
        print("Percurso impossivel!")


def mostrar_arestas():
    print("Vertices:", vertices)
    print("Arestas:")

    for aresta in arestas:
        print(aresta[0], "-", aresta[1])


while True:
    print("\n===== LISTA DE ARESTAS =====")
    print("1 - Inserir vertice")
    print("2 - Remover vertice")
    print("3 - Inserir aresta")
    print("4 - Remover aresta")
    print("5 - Calcular grau dos vertices")
    print("6 - Verificar aresta")
    print("7 - Listar vizinhos")
    print("8 - Verificar percurso")
    print("9 - Mostrar arestas")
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
        mostrar_arestas()

    elif opcao == "0":
        print("Saindo...")
        break

    else:
        print("Opcao invalida!")
