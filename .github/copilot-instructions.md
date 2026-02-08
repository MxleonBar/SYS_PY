# Copilot Instructions: Graph Route Analysis System

## 📐 Project Overview
This is a **graph-based route analysis system** that generates optimal pathways between nodes using degree-based heuristics. The system analyzes all possible routes in a graph and determines the best trajectories based on minimizing or maximizing edge usage.

**Primary Use Case**: Analyzing network routes with intelligent pathfinding through the "trayectoria_grado" algorithm.

---

## 🏗️ Architecture Overview

### Core Components

| File | Purpose | Key Classes/Functions |
|------|---------|----------------------|
| [grapho.py](grapho.py) | Graph data structure | `grapho`, `Nodo`, `Arista` |
| [algoritmos_grafo.py](algoritmos_grafo.py) | Pathfinding algorithms | `trayectoria_grado()`, `mejor_arista()`, `grado_restante()` |
| [RutasAutomaticas.py](RutasAutomaticas.py) | Route generation & analysis | `inicio_fin()`, `analizar_rutas_grado()`, `FilaAnalisis` |
| [CatalogoGrafo.py](CatalogoGrafo.py) | Predefined graph templates | `grafo_7()` (default graph with 8 nodes) |
| [principal.py](principal.py) | CLI menu interface | User interaction loop |
| [utilidades.py](utilidades.py) | Shared utilities | `busca_indice()`, `obtener_grado()`, helper functions |

### Data Flow
```
principal.py (UI) 
  ↓
RutasAutomaticas.py (Route generation & analysis)
  ↓
algoritmos_grafo.py (Pathfinding + degree heuristics)
  ↓
grapho.py (Graph structure + node/edge management)
```

---

## 🔑 Critical Patterns & Conventions

### 1. **Graph Structure (grapho.py)**
```python
# Nodes are objects with two attributes:
node.valor       # String identifier ("A", "B", etc.)
node.conexiones  # List of Arista objects connected to this node

# Edges always store origin and destination:
arista.origen    # Source node object
arista.destino   # Destination node (other end in undirected usage)

# Graph initialization requires two steps:
grafo.agregar_nodo("A")          # Add nodes first
grafo.agregar_arista(nodo_a, nodo_b)  # Then connect them
grafo.actualizar_conexiones()    # CRITICAL: Call this after adding edges!
```

### 2. **Global Graph State Management**
- `RutasAutomaticas.py` maintains **global `migrafo` variable** using `set_grafo()` setter
- **Always call `RutasAutomaticas.set_grafo(migrafo)` after graph changes** (e.g., after `agregar_arista()`)
- This ensures route analysis functions see the updated graph

### 3. **Route Analysis (Degree-Based Heuristic)**
- **Mode="min"**: Finds routes with **minimum edges used** in trajectory
- **Mode="max"**: Finds routes with **maximum remaining degree** preference
- Returns `FilaAnalisis` objects with:
  - `id_ruta`, `nodo_inicio`, `nodo_fin` (route identifiers)
  - `aristas_usadas`, `nodos_visitados` (path metrics)
  - `score` (percentage-based quality metric)
  - `ruta_conclusa` (boolean: reached destination?)

### 4. **Node Lookup Pattern**
```python
# Inefficient approach (O(n) search each time):
indice = busca_indice(grafo.nodos, "A")  # Returns index or None
nodo = grafo.nodos[indice]

# For bulk operations, cache the lookup or use node objects directly
```

### 5. **Spanish Naming Convention**
All user-facing strings and variable names use Spanish:
- `nodos` (nodes), `aristas` (edges), `conexiones` (connections)
- `grado` (degree), `trayectoria` (trajectory), `rutas` (routes)
- Menu options use Spanish descriptions

---

## 🔧 Critical Workflows

### Create a New Graph (Menu Option 2)
1. Input number of nodes and edges
2. Add each node with `grafo.agregar_nodo(valor)`
3. Add each edge with `grafo.agregar_arista(nodo_origen, nodo_destino)`
4. **Must call** `grafo.actualizar_conexiones()` after edges
5. **Must call** `RutasAutomaticas.set_grafo(grafo)` to sync route analysis

### Analyze Routes (Menu Option 4)
```python
# Generate analysis with degree heuristic
tabla = RutasAutomaticas.analizar_rutas_grado(modo="min")
# tabla = list of FilaAnalisis objects, sorted by score
RutasAutomaticas.imprimir_tabla_analisis(tabla)
```

### Generate Automatic Routes (Menu Option 5)
```python
rutas = RutasAutomaticas.inicio_fin()
# Returns: [(nodo_A, nodo_B), (nodo_A, nodo_C), ...]
# Includes all directional pairs except i→i (self-loops)
```

---

## ⚠️ Common Pitfalls

1. **Forgetting `actualizar_conexiones()`** → Node connections not updated; pathfinding fails
2. **Not calling `RutasAutomaticas.set_grafo()`** → Route analysis operates on stale graph
3. **Direct index access without validation** → `busca_indice()` returns `None` if node missing; crashes on `grafo.nodos[None]`
4. **Confusing node objects vs. node values** → Methods expect `Nodo` objects, not strings
5. **Assuming routes are undirected** → `(A→B)` and `(B→A)` are generated separately and counted separately

---

## 🛠️ Development Tips

- **Extending algorithms**: Modify `algoritmos_grafo.py`'s `trayectoria_grado()` function; maintains `mejor_arista()` logic
- **Adding graph templates**: Create new functions in `CatalogoGrafo.py` following `grafo_7()` pattern
- **Testing routes**: Use the DOCUMENTACION_FLUJO.md file as reference for expected behavior
- **Debug graph state**: Print `grafo.nodos`, `grafo.aristas`, and individual node's `.conexiones` list

---

## 📋 Files to Reference When...

| Need | File | Sections |
|------|------|----------|
| Understanding route analysis | [DOCUMENTACION_FLUJO.md](DOCUMENTACION_FLUJO.md) | Paso 3-5 (full flow explanation) |
| Modifying pathfinding logic | [algoritmos_grafo.py](algoritmos_grafo.py) | `trayectoria_grado()` function |
| Adding new operation to menu | [principal.py](principal.py) | Main while loop (add elif for new option) |
| Checking node/edge validity | [utilidades.py](utilidades.py) | `validar_nodo_existe()`, `obtener_grado()` |
