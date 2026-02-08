"""
Módulo de algoritmos para grafos.
Contiene algoritmos de búsqueda y análisis de trayectorias.
"""


def grado_restante(nodo, aristas_usadas):
    """
    Calcula el número de aristas disponibles (no usadas) de un nodo.
    
    Parámetros:
        nodo: El nodo a analizar
        aristas_usadas: Conjunto de aristas ya usadas
        
    Retorna:
        int: Número de aristas disponibles
    """
    contador = 0
    for arista in nodo.conexiones:
        if arista not in aristas_usadas:
            contador += 1
    return contador


def obtener_candidatas(nodo, aristas_usadas):
    """
    Obtiene las aristas disponibles (no usadas) de un nodo.
    
    Parámetros:
        nodo: El nodo del cual obtener las aristas
        aristas_usadas: Conjunto de aristas ya usadas
        
    Retorna:
        list: Lista de aristas disponibles
    """
    candidatas = []
    for arista in nodo.conexiones:
        if arista not in aristas_usadas:
            candidatas.append(arista)
    return candidatas


def obtener_siguiente(arista, actual):
    """
    Obtiene el nodo destino de una arista en un grafo no dirigido.
    
    Parámetros:
        arista: La arista a procesar
        actual: El nodo actual
        
    Retorna:
        Nodo: El nodo al otro extremo de la arista
    """
    if arista.origen == actual:
        siguiente = arista.destino
    else:
        siguiente = arista.origen
    return siguiente


def mejor_arista(ar, valor, mejor_arista, mejor_valor, modo="max"):
    """
    Determina la mejor arista según la heurística especificada.
    
    Parámetros:
        ar: Arista actual a comparar
        valor: Valor de la heurística para la arista actual
        mejor_arista: La mejor arista encontrada hasta ahora
        mejor_valor: El mejor valor encontrado hasta ahora
        modo: "max" para máximo, "min" para mínimo
        
    Retorna:
        tuple: (mejor_arista, mejor_valor) actualizado
    """
    if mejor_arista is None:
        mejor_arista = ar
        mejor_valor = valor
    else:
        if modo == "max":
            if valor > mejor_valor:
                mejor_arista = ar
                mejor_valor = valor
        else:  # modo == "min"
            if valor < mejor_valor:
                mejor_arista = ar
                mejor_valor = valor
    return mejor_arista, mejor_valor


def trayectoria(grafo, inicio, fin):
    """
    Busca una trayectoria simple (primera arista disponible).
    
    Parámetros:
        grafo: El grafo donde buscar
        inicio: Nodo de inicio
        fin: Nodo de destino
        
    Retorna:
        list: Trayectoria encontrada, o None si no existe
    """
    if inicio == fin:
        return [inicio]

    camino = [inicio]
    actual = inicio
    usadas = set()

    while actual != fin:
        avance = False

        for a in actual.conexiones:
            if a in usadas:
                continue

            if a.origen == actual:
                siguiente = a.destino
            else:
                siguiente = a.origen

            usadas.add(a)
            camino.append(siguiente)
            actual = siguiente
            avance = True
            break

        if not avance:
            print(f"Trayectoria Inconclusa: {inicio.valor} → {fin.valor}, recorrido: {camino}")
            return None

    return camino


def trayectoria_grado(grafo, inicio, fin, modo="min"):
    """
    Encuentra una trayectoria usando heurística de grado (máximo o mínimo).
    
    Parámetros:
        grafo: El grafo donde buscar
        inicio: Nodo de inicio
        fin: Nodo de destino
        modo: "max" para máximo grado, "min" para mínimo grado
        
    Retorna:
        list: Trayectoria encontrada, o None si no existe
    """
    if inicio == fin:
        return [inicio]

    camino = [inicio]
    actual = inicio
    usadas = set()

    while actual != fin:
        candidatas = obtener_candidatas(actual, usadas)
        if not candidatas:
            print(f"Trayectoria inconclusa: {inicio.valor} → {fin.valor}, recorrido: {camino}")
            return None

        mejor_arista_encontrada = None
        mejor_valor_encontrado = None

        for ar in candidatas:
            siguiente = obtener_siguiente(ar, actual)
            valor = grado_restante(siguiente, usadas)
            mejor_arista_encontrada, mejor_valor_encontrado = mejor_arista(
                ar, valor, mejor_arista_encontrada, mejor_valor_encontrado, modo
            )

        usadas.add(mejor_arista_encontrada)
        siguiente = obtener_siguiente(mejor_arista_encontrada, actual)
        camino.append(siguiente)
        actual = siguiente

    return camino
