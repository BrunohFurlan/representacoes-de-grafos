## INTEGRANTES

- BRUNO HENRIQUE FURLAN - RA: 2078272
- FELIPE VICENTE - RA: 2027906
- ALESSANDRO JUNIOR - RA: 2022983

## ALGORITMO DE DIJKSTRA

Implementado no arquivo `lista_adjacencia.py`, em cima da representacao por **lista de adjacencia**.

As arestas agora tem peso (guardado no dicionario `pesos`). Pesos negativos nao sao aceitos, pois o Dijkstra nao funciona com eles.

| Funcao | O que faz |
|---|---|
| `dijkstra(origem)` | Calcula a menor distancia da origem ate todos os vertices e guarda de qual vertice cada um foi alcancado |
| `montar_caminho(anteriores, destino)` | Monta o caminho da origem ate o destino |
| `mostrar_distancias(origem)` | Opcao 10 do menu: mostra custo e caminho ate todos os vertices |
| `menor_caminho(origem, destino)` | Opcao 11 do menu: mostra o menor caminho e o custo total entre dois vertices |

Para executar:

```bash
python lista_adjacencia.py
```
