"""Descripcion del archivo: Este archivo es el punto de entrada principal del programa.
   Contiene el menú de opciones para interactuar con el grafo, así como la lógica
   para crear grafos, imprimir su información, analizar rutas por grado y generar
   rutas automáticas. El programa utiliza funciones y clases definidas en otros
   módulos como grapho.py, CatalogoGrafo.py y RutasAutomaticas.py."""

import grapho
import CatalogoGrafo
import RutasAutomaticas as RutasAutomaticas
from utilidades import busca_indice, validar_nodo_existe, obtener_grado, imprimir_separador

op=0  # CAMBIO: Iniciar en 0 en lugar de 1 para que el while se ejecute

migrafo=CatalogoGrafo.grafo_7()

# Mandar la info de migrafo a rutas automáticas para que pueda generar las rutas
RutasAutomaticas.set_grafo(migrafo)

#migrafo=grapho.grapho()
#migrafo2=grapho.grapho()

while(op!=1):  # Mientras op no sea 1, continuar mostrando el menú
    print("\n" + "="*70)
    print("MENU DE GRAFOS - ANÁLISIS DE RUTAS CON TRAYECTORIA GRADO")
    print("="*70)
    print("\n[OPERACIONES BÁSICAS]")
    print("1.- Salir")
    print("2.- Crear Grafo")
    print("3.- Imprimir Grafo")
    print("4.- Trayectoria por Grado (Min)")
    print("5.- Rutas Automáticas")
    print("="*70)
    
    op=int(input("Teclea una opción: "))

    if(op==1):
        print("\nHasta la vista, gracias por usar el análisis de grafos.")

    elif(op==2):
        num_nodos=int(input("Cuantos nodos tiene el grafo"))
        num_aristas=int(input("Cuantas aristas tiene el grafo"))

        for i in range(0,num_nodos,1):
            valor_nodo=input("Teclea el valor del nodo ")
            migrafo.agregar_nodo(valor_nodo)

        for i in range(0,num_aristas,1):
            valor_origen = input("Teclea el valor del origen ")
            indice_origen = busca_indice(migrafo.nodos,valor_origen)
            valor_destino = input("Teclea el valor del destino ")
            indice_destino = busca_indice(migrafo.nodos,valor_destino)
            migrafo.agregar_arista(migrafo.nodos[indice_origen],migrafo.nodos[indice_destino])

        migrafo.actualizar_conexiones()
        
        # Actualizar grafo global en RutasAutomaticas
        RutasAutomaticas.set_grafo(migrafo)

    elif(op==3):
        print("\n" + "="*70)
        print("INFORMACIÓN DEL GRAFO")
        print("="*70)
        print("Nodos: ",migrafo.nodos)
        print("Aristas: ",migrafo.aristas)
        print("\nDetalle de conexiones por nodo:")
        for n in migrafo.nodos:
            print(f"  Nodo {n.valor}: {n.conexiones}")
        print("="*70)

    elif(op==4):
        # Analizar TODAS las rutas con trayectoria_grado
        tabla = RutasAutomaticas.analizar_rutas_grado(modo="min")
        RutasAutomaticas.imprimir_tabla_analisis(tabla)

    elif(op==5):
        # Generar rutas automáticas a partir de los nodos del grafo
        rutas = RutasAutomaticas.inicio_fin()
        
        print("\n" + "="*70)
        print("RUTAS AUTOMÁTICAS")
        print("="*70)
        print(f"Total de rutas únicas: {len(rutas)}")
        print("\nRutas generadas:")
        for idx, (inicio, fin) in enumerate(rutas, 1):
            print(f"  {idx}. {inicio} → {fin}")
        print("="*70)
