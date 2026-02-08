"""Descripcion del archivo: Este archivo contiene la clase grapho,
   que representa un grafo con nodos y aristas.
   La clase incluye métodos para agregar nodos y aristas,
   así como para actualizar las conexiones de cada nodo. 
   Además, se definen clases internas Nodo y Arista para representar los componentes del grafo."""

from collections import deque

class grapho:
    """Clase que representa un grafo con nodos y aristas."""
    
    def __init__(self):
        self.nodos = []
        self.aristas = []

    class Nodo:
        """Representa un nodo del grafo."""
        def __init__(self, valor):
            self.valor = valor
            self.conexiones = []

        def __repr__(self):
            return self.valor

    class Arista:
        """Representa una arista del grafo."""
        def __init__(self, origen, destino):
            self.origen = origen
            self.destino = destino

        def __repr__(self):
            return self.origen.valor + "-" + self.destino.valor

    def __repr__(self):
        """Representación del grafo."""
        return f"Grafo(nodos={len(self.nodos)}, aristas={len(self.aristas)})"

    def agregar_nodo(self, valor):
        """
        Agrega un nodo al grafo.
        
        Parámetros:
            valor: Valor/identificador del nodo
            
        Retorna:
            Nodo: El nodo creado
        """
        nodo = self.Nodo(valor)
        self.nodos.append(nodo)
        return nodo

    def agregar_arista(self, origen, destino):
        """
        Agrega una arista al grafo.
        
        Parámetros:
            origen: Nodo de origen
            destino: Nodo de destino
        """
        arista = self.Arista(origen, destino)
        self.aristas.append(arista)

    def actualizar_conexiones(self):
        """
        Actualiza las conexiones de cada nodo.
        Debe llamarse después de agregar todas las aristas.
        """
        for i, n in enumerate(self.nodos):
            for a in self.aristas:
                if (n == a.origen or n == a.destino):
                    self.nodos[i].conexiones.append(a)



