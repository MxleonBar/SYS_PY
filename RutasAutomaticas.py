"""Descripcion del archivo: Este archivo contiene funciones para generar rutas automáticas entre nodos de un grafo. 
   Incluye la función principal para generar todas las rutas posibles entre nodos."""

# Variable global para almacenar el grafo
migrafo = None

# Importar funciones compartidas
from utilidades import busca_indice, obtener_grado, validar_nodo_existe, imprimir_separador, procesar_trayectoria
from algoritmos_grafo import trayectoria_grado


def set_grafo(grafo):
    """Establecer el grafo global."""
    global migrafo
    migrafo = grafo


def inicio_fin():
    """
    Genera y retorna TODAS las rutas automáticas posibles.
    
    Retorna: [(nodo_origen, nodo_destino), ...]
    """
    inicios = migrafo.nodos
    fines = migrafo.nodos
    Rutas = []
    
    for i in inicios:
        for j in fines:
            if i != j and (j, i) not in Rutas:
                Rutas.append((i, j))
    
    return Rutas


class FilaAnalisis:
    """Representa una fila de análisis de trayectoria."""
    def __init__(self, id_ruta, nodo_inicio, nodo_fin, grado_inicio, grado_fin, 
                 aristas_usadas, nodos_visitados, ruta_conclusa):
        self.id_ruta = id_ruta
        self.nodo_inicio = nodo_inicio
        self.nodo_fin = nodo_fin
        self.grado_inicio = grado_inicio
        self.grado_fin = grado_fin
        self.aristas_usadas = aristas_usadas
        self.nodos_visitados = nodos_visitados
        self.ruta_conclusa = ruta_conclusa
        
        # Calcular score
        if ruta_conclusa:
            self.score = 100 / nodos_visitados
        else:
            self.score = 0


def analizar_rutas_grado(modo="min"):
    """
    Analiza TODAS las rutas usando trayectoria_grado.
    Retorna tabla con análisis completo.
    
    Parámetros:
        modo: "min" o "max"
        
    Retorna:
        list: Lista de FilaAnalisis con los resultados
    """
    rutas = inicio_fin()
    DataSet = []
    
    for idx, ruta in enumerate(rutas, 1):
        # Desempacar ruta
        id_ruta = idx
        nodo_inicio, nodo_fin = ruta
        
        # Calcular trayectoria usando algoritmo de grado
        trayectoria = trayectoria_grado(migrafo, nodo_inicio, nodo_fin, modo)
        
        # Procesar trayectoria: contar nodos/aristas y determinar si fue conclusa
        resultado = procesar_trayectoria(trayectoria, nodo_fin)
        nodos_visitados = resultado['nodos_visitados']
        aristas_usadas = resultado['aristas_usadas']
        ruta_conclusa = resultado['ruta_conclusa']
        
        # Obtener grados
        grado_inicio = len(nodo_inicio.conexiones)
        grado_fin = len(nodo_fin.conexiones)
        
        # Crear fila
        fila = FilaAnalisis(
            id_ruta, 
            nodo_inicio.valor, 
            nodo_fin.valor,
            grado_inicio, 
            grado_fin,
            aristas_usadas, 
            nodos_visitados, 
            ruta_conclusa
        )
        
        DataSet.append(fila)
    
    return DataSet


def imprimir_tabla_analisis(DataSet):
    """Imprime la tabla de análisis de forma formateada."""
    print("\n" + "="*120)
    print("ANÁLISIS DE TRAYECTORIAS - TRAYECTORIA_GRADO (MIN)")
    print("="*120)
    print(f"{'ID':<4} | {'Inicio':<8} | {'Fin':<8} | {'Grado I':<8} | {'Grado F':<8} | {'Aristas':<8} | {'Nodos':<8} | {'Conclusa':<10} | {'Score':<8}")
    print("-"*120)
    
    for fila in DataSet:
        print(f"{fila.id_ruta:<4} | {fila.nodo_inicio:<8} | {fila.nodo_fin:<8} | {fila.grado_inicio:<8} | {fila.grado_fin:<8} | {fila.aristas_usadas:<8} | {fila.nodos_visitados:<8} | {fila.ruta_conclusa:<10} | {fila.score:<8.2f}")
    
    print("="*120)






