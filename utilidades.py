"""
Módulo de utilidades compartidas entre módulos.
Contiene funciones comunes reutilizables.
"""


def busca_indice(nodos, valor):
    for i, n in enumerate(nodos):
        if valor == n.valor:
            return i
    return None


def validar_nodo_existe(nodos, valor):
    """
    Verifica si un nodo existe en la lista.
    
    Parámetros:
        nodos: Lista de nodos
        valor: Valor a buscar
        
    Retorna:
        bool: True si existe, False si no
    """
    return busca_indice(nodos, valor) is not None


def imprimir_separador(ancho=70, caracter="="):
    """
    Imprime una línea separadora.
    
    Parámetros:
        ancho: Ancho de la línea (por defecto 70)
        caracter: Carácter a usar (por defecto "=")
    """
    print(caracter * ancho)


def procesar_trayectoria(trayectoria, nodo_fin):
    
    if trayectoria:
        nodos_visitados = len(trayectoria)
        aristas_usadas = len(trayectoria) - 1
        
        # Verificar si la trayectoria llegó al nodo final
        ultimo_nodo = trayectoria[-1]
        if ultimo_nodo == nodo_fin:
            ruta_conclusa = True
        else:
            ruta_conclusa = False
    else:
        nodos_visitados = 0
        aristas_usadas = 0
        ruta_conclusa = False
    
    return {
        'nodos_visitados': nodos_visitados,
        'aristas_usadas': aristas_usadas,
        'ruta_conclusa': ruta_conclusa
    }
