import time

# -------- Definición del nodo (como en el ejemplo) --------
class Nodo:
    def __init__(self, valor):
        self.valor = valor
        self.izquierdo = None
        self.derecho = None

# -------- Recorridos que IMPRIMEN (igual que la diapositiva) --------
def recorrido_preorden(nodo):
    if nodo:
        print(nodo.valor, end=" ")
        recorrido_preorden(nodo.izquierdo)
        recorrido_preorden(nodo.derecho)

def recorrido_inorden(nodo):
    if nodo:
        recorrido_inorden(nodo.izquierdo)
        print(nodo.valor, end=" ")
        recorrido_inorden(nodo.derecho)

def recorrido_postorden(nodo):
    if nodo:
        recorrido_postorden(nodo.izquierdo)
        recorrido_postorden(nodo.derecho)
        print(nodo.valor, end=" ")

# -------- Versión SIN impresión (para medir tiempo limpio) --------
def preorden_lista(nodo, res):
    if nodo:
        res.append(nodo.valor)
        preorden_lista(nodo.izquierdo, res)
        preorden_lista(nodo.derecho, res)

def inorden_lista(nodo, res):
    if nodo:
        inorden_lista(nodo.izquierdo, res)
        res.append(nodo.valor)
        inorden_lista(nodo.derecho, res)

def postorden_lista(nodo, res):
    if nodo:
        postorden_lista(nodo.izquierdo, res)
        postorden_lista(nodo.derecho, res)
        res.append(nodo.valor)

def medir(func, raiz, repeticiones=10000):
    inicio = time.time()
    for _ in range(repeticiones):
        res = []
        func(raiz, res)
    fin = time.time()
    return fin - inicio

# -------- Construir el árbol EXACTO del ejemplo --------
#           1
#         /   \
#        2     3
#       / \   / \
#      4  5  6  7
raiz = Nodo(1)
raiz.izquierdo = Nodo(2)
raiz.derecho   = Nodo(3)
raiz.izquierdo.izquierdo = Nodo(4)
raiz.izquierdo.derecho   = Nodo(5)
raiz.derecho.izquierdo   = Nodo(6)
raiz.derecho.derecho     = Nodo(7)

# -------- Mostrar recorridos como en la slide --------
print("Preorden:  ", end="")
recorrido_preorden(raiz)      # Esperado: 1 2 4 5 3 6 7
print("\nInorden:   ", end="")
recorrido_inorden(raiz)       # Esperado: 4 2 5 1 6 3 7
print("\nPostorden: ", end="")
recorrido_postorden(raiz)     # Esperado: 4 5 2 6 7 3 1
print("\n")

# -------- Medición de tiempo (sin prints) --------
REP = 20000
t_pre  = medir(preorden_lista, raiz, REP)
t_in   = medir(inorden_lista,  raiz, REP)
t_post = medir(postorden_lista, raiz, REP)

print(f"Tiempos con time.time() en {REP} repeticiones:")
print(f"  Preorden : {t_pre:.6f} s")
print(f"  Inorden  : {t_in:.6f} s")
print(f"  Postorden: {t_post:.6f} s")
