import grapho


def busca_indice(g,v):
    for i,n in enumerate(g):
        if(v==n.valor):
            return i

def grafo_7():

    grafo_temp=grapho.grapho()

    grafo_temp.agregar_nodo("A")
    grafo_temp.agregar_nodo("B")
    grafo_temp.agregar_nodo("C")
    grafo_temp.agregar_nodo("D")
    grafo_temp.agregar_nodo("E")
    grafo_temp.agregar_nodo("F")
    grafo_temp.agregar_nodo("G")
    grafo_temp.agregar_nodo("H")

    indice_origen=busca_indice(grafo_temp.nodos,"A")
    indice_destino=busca_indice(grafo_temp.nodos,"B")
    grafo_temp.agregar_arista(grafo_temp.nodos[indice_origen],grafo_temp.nodos[indice_destino])

    indice_origen = busca_indice(grafo_temp.nodos, "B")
    indice_destino = busca_indice(grafo_temp.nodos, "C")
    grafo_temp.agregar_arista(grafo_temp.nodos[indice_origen], grafo_temp.nodos[indice_destino])

    indice_origen = busca_indice(grafo_temp.nodos, "C")
    indice_destino = busca_indice(grafo_temp.nodos, "D")
    grafo_temp.agregar_arista(grafo_temp.nodos[indice_origen], grafo_temp.nodos[indice_destino])

    indice_origen = busca_indice(grafo_temp.nodos, "D")
    indice_destino = busca_indice(grafo_temp.nodos, "A")
    grafo_temp.agregar_arista(grafo_temp.nodos[indice_origen], grafo_temp.nodos[indice_destino])

    indice_origen = busca_indice(grafo_temp.nodos, "A")
    indice_destino = busca_indice(grafo_temp.nodos, "C")
    grafo_temp.agregar_arista(grafo_temp.nodos[indice_origen], grafo_temp.nodos[indice_destino])

    indice_origen = busca_indice(grafo_temp.nodos, "C")
    indice_destino = busca_indice(grafo_temp.nodos, "E")
    grafo_temp.agregar_arista(grafo_temp.nodos[indice_origen], grafo_temp.nodos[indice_destino])

    indice_origen = busca_indice(grafo_temp.nodos, "E")
    indice_destino = busca_indice(grafo_temp.nodos, "F")
    grafo_temp.agregar_arista(grafo_temp.nodos[indice_origen], grafo_temp.nodos[indice_destino])

    indice_origen = busca_indice(grafo_temp.nodos, "F")
    indice_destino = busca_indice(grafo_temp.nodos, "G")
    grafo_temp.agregar_arista(grafo_temp.nodos[indice_origen], grafo_temp.nodos[indice_destino])

    indice_origen = busca_indice(grafo_temp.nodos, "G")
    indice_destino = busca_indice(grafo_temp.nodos, "H")
    grafo_temp.agregar_arista(grafo_temp.nodos[indice_origen], grafo_temp.nodos[indice_destino])

    indice_origen = busca_indice(grafo_temp.nodos, "H")
    indice_destino = busca_indice(grafo_temp.nodos, "E")
    grafo_temp.agregar_arista(grafo_temp.nodos[indice_origen], grafo_temp.nodos[indice_destino])

    indice_origen = busca_indice(grafo_temp.nodos, "E")
    indice_destino = busca_indice(grafo_temp.nodos, "G")
    grafo_temp.agregar_arista(grafo_temp.nodos[indice_origen], grafo_temp.nodos[indice_destino])

    indice_origen = busca_indice(grafo_temp.nodos, "A")
    indice_destino = busca_indice(grafo_temp.nodos, "G")
    grafo_temp.agregar_arista(grafo_temp.nodos[indice_origen], grafo_temp.nodos[indice_destino])

    grafo_temp.actualizar_conexiones()
    return grafo_temp



