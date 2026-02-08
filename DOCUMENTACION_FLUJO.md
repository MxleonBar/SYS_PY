# 📚 Documentación: Flujo de Información - Opción 4

## 🎯 Objetivo
Cuando seleccionas **Opción 4**, el programa analiza **TODAS las rutas posibles** en el grafo y calcula automáticamente la mejor trayectoria para cada una usando el algoritmo **trayectoria_grado()**.

---

## 1️⃣ **¿Qué es un Grafo? (Contexto)**

Un **grafo** es un conjunto de:
- **Nodos (vértices)**: Puntos (A, B, C, D...)
- **Aristas (conexiones)**: Líneas que unen nodos (A→B, B→C...)

**Ejemplo:**
```
    A ----→ B
    ↓       ↓
    C ----→ D
```

---

## 2️⃣ **Concepto de Rutas Automáticas**

Una **ruta** es un par (origen, destino).

**Ejemplo con 3 nodos (A, B, C):**
```
Rutas posibles:
  1. A → B
  2. A → C
  3. B → A
  4. B → C
  5. C → A
  6. C → B
```

Se evitan duplicados como "A→B" Y "B→A" al mismo tiempo, pero SÍ se generan ambas direcciones para grafos dirigidos.

---

## 3️⃣ **Concepto de Trayectoria**

Una **trayectoria** es el **camino recorrido** desde inicio hasta fin.

**Ejemplo:**
```
Ruta solicitada: A → D
Trayectoria encontrada: [A, C, D]
  - Nodos visitados: 3
  - Aristas usadas: 2
```

---

## 4️⃣ **Programación Orientada a Objetos (POO)**

### 📦 Clase `FilaAnalisis`

```python
class FilaAnalisis:
    def __init__(self, id_ruta, nodo_inicio, nodo_fin, ...):
        self.id_ruta = id_ruta           # Número identificador
        self.nodo_inicio = nodo_inicio   # Nodo de partida
        self.nodo_fin = nodo_fin         # Nodo de llegada
        self.grado_inicio = 3            # Aristas del nodo inicio
        self.aristas_usadas = 2          # Aristas en la trayectoria
        self.nodos_visitados = 3         # Nodos en la trayectoria
        self.ruta_conclusa = True        # ¿Llegó al destino?
        self.score = 33.33               # Calificación
```

**¿Por qué es POO?**
- `FilaAnalisis` es una **clase** (plantilla)
- Cada fila de la tabla es un **objeto** (instancia de la clase)
- Cada objeto guarda su propia información

---

## 5️⃣ **Flujo Completo: Paso a Paso**

### **PASO 1: Usuario selecciona opción 4**
```
principal.py:
    tabla = RutasAutomaticas.analizar_rutas_grado(modo="min")
    RutasAutomaticas.imprimir_tabla_analisis(tabla)
```

### **PASO 2: Generar todas las rutas**
```python
def analizar_rutas_grado():
    rutas = generar_rutas_automaticas()
    # Retorna: [(A,B), (A,C), (B,C), ...]
```

### **PASO 3: Analizar cada ruta**
```python
tabla = []

for idx, ruta in enumerate(rutas, 1):
    nodo_inicio, nodo_fin = ruta  # Desempacar: (A,B) → A, B
    
    # Calcular trayectoria para ESTA ruta específica
    trayectoria = migrafo.trayectoria_grado(nodo_inicio, nodo_fin, "min")
    # Retorna: [A, C, B] (ejemplo del mejor camino con grado mínimo)
```

### **PASO 4: Extraer datos de la trayectoria**
```python
    # ¿La trayectoria llegó al destino?
    ruta_conclusa = (trayectoria[-1] == nodo_fin)  # True o False
    #[-1] significa "último elemento de la lista"
    
    # Contar elementos
    if ruta_conclusa:
        nodos_visitados = len(trayectoria)      # Ej: 3
        aristas_usadas = len(trayectoria) - 1   # Ej: 2
    else:
        nodos_visitados = 0
        aristas_usadas = 0
```

### **PASO 5: Obtener grados del grafo completo**
```python
    # Nota: Estos son TODOS los aristas del nodo en el grafo
    # NO solo los usados en la trayectoria
    grado_inicio = obtener_grado(nodo_inicio)  # Ej: 3
    grado_fin = obtener_grado(nodo_fin)        # Ej: 2
```

### **PASO 6: Calcular score**
```python
    if ruta_conclusa:
        score = 100 / nodos_visitados  # Menos nodos = mejor score
    else:
        score = 0  # Ruta inconclusa = sin puntos
```

### **PASO 7: Crear objeto y agregar a tabla**
```python
    fila = FilaAnalisis(
        id_ruta=idx,
        nodo_inicio=nodo_inicio.valor,
        nodo_fin=nodo_fin.valor,
        grado_inicio=grado_inicio,
        grado_fin=grado_fin,
        aristas_usadas=aristas_usadas,
        nodos_visitados=nodos_visitados,
        ruta_conclusa=ruta_conclusa
    )
    tabla.append(fila)  # Agregar a la tabla
```

### **PASO 8: Repetir para todas las rutas**
```python
    # El loop continúa con la siguiente ruta
    # idx=2, ruta=(A,C) → crear otra fila
    # idx=3, ruta=(B,C) → crear otra fila
    # ...
```

### **PASO 9: Imprimir tabla formateada**
```python
def imprimir_tabla_analisis(tabla):
    for fila in tabla:
        print (fila.id_ruta, fila.nodo_inicio, fila.nodo_fin, ...)
```

**Resultado en pantalla:**
```
ID | Inicio | Fin | Grado I | Grado F | Aristas | Nodos | Conclusa | Score
1  |   A    |  B  |    3    |    2    |    1    |   2   |    SI    | 50.00
2  |   A    |  C  |    3    |    4    |    1    |   2   |    SI    | 50.00
3  |   B    |  C  |    2    |    4    |    1    |   2   |    SI    | 50.00
...
```

---

## 6️⃣ **Conceptos Clave de Sistemas Inteligentes**

En el contexto de **Sistemas Inteligentes**:

| Concepto | Qué es | Función |
|----------|--------|---------|
| **Grafo** | Representación del problema | Modela espacios de búsqueda |
| **Nodos** | Estados posibles | Cada nodo = un estado del sistema |
| **Aristas** | Conexiones entre estados | Acciones posibles |
| **Trayectoria** | Secuencia de estados | Solución del problema |
| **Heurística (grado)** | Función de evaluación | Guía la búsqueda inteligentemente |
| **Score** | Calidad de la solución | Compara diferentes trayectorias |

**¿Por qué `trayectoria_grado("min")`?**
- Busca eficiencia: menos nodos visitados = mejor solución
- Es una **heurística voraz (greedy)** que toma decisiones locales óptimas

---

## 7️⃣ **Diferencia: Grado vs Trayectoria**

```
GRADO (total en el grafo):
  Nodo A tiene 3 conexiones en el grafo completo
  └─ Se usa para la HEURÍSTICA

TRAYECTORIA (camino específico):
  Para ir de A a B usamos [A, C, B]
  └─ Se usa para contar NODOS y ARISTAS reales
```

---

## 8️⃣ **Pseudocódigo Resumido**

```python
tabla = []

for cada_ruta en rutas_posibles:
    inicio, fin = desempacar(cada_ruta)
    
    trayectoria = calcular_mejor_camino(inicio, fin)
    
    if trayectoria_llegó_al_destino(trayectoria):
        conclusa = True
        nodos = contar_nodos(trayectoria)
        score = 100 / nodos
    else:
        conclusa = False
        score = 0
    
    grado_inicio = contar_conexiones_en_grafo(inicio)
    grado_fin = contar_conexiones_en_grafo(fin)
    
    fila = crear_objeto_FilaAnalisis(...)
    tabla.agregar(fila)

mostrar_tabla(tabla)
```

---

## 9️⃣ **Ejemplo Completo Concreto**

**Grafo:**
```
A(3 conexiones) → B(1 conexión)
       ↓              ↓
C(4 conexiones) → D(2 conexiones)
```

**Ejecución Opción 4:**

| Iteración | Ruta | Trayectoria | Conclusa | Nodos | Score |
|-----------|------|-------------|----------|-------|-------|
| 1 | A→B | [A, B] | SI | 2 | 50.00 |
| 2 | A→C | [A, C] | SI | 2 | 50.00 |
| 3 | A→D | [A, C, D] | SI | 3 | 33.33 |
| 4 | B→A | [B, A] | SI | 2 | 50.00 |
| 5 | B→C | [B, A, C] | SI | 3 | 33.33 |
| 6 | B→D | [B, A, C, D] | SI | 4 | 25.00 |
| 7 | C→A | [C, A] | SI | 2 | 50.00 |
| 8 | C→B | [C, A, B] | SI | 3 | 33.33 |
| ... | ... | ... | ... | ... | ... |

---

## 🔟 **Palabras Clave**

- **Objeto**: Instancia de una clase con datos propios
- **Clase**: Plantilla para crear objetos
- **Método**: Función dentro de una clase
- **Heurística**: Estrategia para guiar la búsqueda
- **Dataset/Tabla**: Conjunto de datos organizados

---

## 📌 **Resumen Final**

1. **Generamos** todas las rutas automáticamente
2. **Calculamos** la mejor trayectoria para cada ruta
3. **Extraemos** información de cada trayectoria
4. **Creamos** objetos `FilaAnalisis` (POO)
5. **Almacenamos** en tabla (dataset)
6. **Mostramos** resultados formateados

**Todo esto es un ejemplo de Sistema Inteligente que:**
- ✅ Busca soluciones (trayectorias)
- ✅ Evalúa calidad (score)
- ✅ Usa heurísticas (grado mínimo)
- ✅ Organiza datos (tabla/dataset)
