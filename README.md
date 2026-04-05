# Sistema de Gestión de Clientes - Banco

Sistema de simulación para la gestión de clientes en un banco, implementado en Python. Utiliza estructuras de datos clásicas (cola, pila y búsqueda binaria) para administrar la fila de atención.

---

## Estructuras de Datos Utilizadas

### Cola (Queue - FIFO)
Se utiliza una **cola** para gestionar la fila de clientes. Funciona con el principio **FIFO** (First In, First Out): el primer cliente en llegar es el primero en ser atendido.

- **Agregar cliente:** se añade al final de la cola con `append()`.
- **Atender cliente:** se retira del inicio de la cola con `pop(0)`.

### Pila (Stack - LIFO)
Se utiliza una **pila** para registrar todas las acciones realizadas y poder deshacerlas. Funciona con el principio **LIFO** (Last In, First Out): la última acción registrada es la primera en deshacerse.

- **Registrar acción:** se añade al tope de la pila con `append()`.
- **Deshacer acción:** se retira del tope con `pop()` y se revierte la operación.

### Búsqueda Binaria
Se utiliza un algoritmo de **búsqueda binaria** para localizar clientes por nombre de manera eficiente.

- Se ordena una copia de la cola alfabéticamente por nombre.
- Se compara el nombre buscado con el elemento del medio.
- Si coincide, se retorna el cliente. Si no, se descarta la mitad donde no puede estar y se repite.
- **Complejidad:** O(log n), más eficiente que buscar uno por uno O(n).

---

## Clases

### `Cliente`
Representa a un cliente del banco.

| Atributo | Tipo | Descripción |
|---|---|---|
| `nombre` | `str` | Nombre del cliente |
| `hora_llegada` | `str` | Hora en que llegó al banco (formato HH:MM:SS) |

### `Accion`
Representa una acción realizada en el sistema (agregar o atender un cliente).

| Atributo | Tipo | Descripción |
|---|---|---|
| `cliente` | `Cliente` | Cliente asociado a la acción |
| `tipo` | `str` | Tipo de acción: `"Agregar"` o `"Atender"` |
| `hora_inicio` | `str` | Hora en que se realizó la acción |

### `Nodo`
Estructura de nodo para un árbol binario.

| Atributo | Tipo | Descripción |
|---|---|---|
| `cliente` | `Cliente` | Cliente almacenado en el nodo |
| `izquierda` | `Nodo` | Referencia al hijo izquierdo |
| `derecha` | `Nodo` | Referencia al hijo derecho |

### `ColaClientes`
Clase principal que gestiona la cola de clientes, la pila de acciones y la búsqueda.

| Método | Descripción |
|---|---|
| `agregar_cliente(cliente)` | Agrega un cliente al final de la cola y registra la acción en la pila |
| `atender_cliente()` | Atiende al primer cliente de la cola (FIFO) y registra la acción |
| `ver_primero()` | Retorna el primer cliente sin sacarlo de la cola |
| `esta_vacia()` | Verifica si la cola está vacía |
| `mostrar_cola()` | Muestra todos los clientes en la fila con nombre y hora de llegada |
| `pila_vacia()` | Verifica si la pila de acciones está vacía |
| `mostrar_pila()` | Muestra el historial de acciones realizadas |
| `deshacer_acciones()` | Deshace la última acción (revierte agregar o atender) |
| `buscar_cliente(nombre)` | Busca un cliente por nombre usando búsqueda binaria |

---

## Menú de Opciones

```
1. Agregar cliente        → Solicita nombre y lo agrega a la fila
2. Atender cliente        → Atiende al primer cliente en la fila
3. Deshacer última acción → Revierte la última operación realizada
4. Buscar cliente         → Busca un cliente por nombre (búsqueda binaria)
5. Salir                  → Termina el programa
```

---

## Ejecución

```bash
python banco.py
```

---

## Ejemplo de Uso

```
Bienvenido al sistema
1. Agregar cliente

> 1
Bienvenido a su banco, ingrese su nombre: Ana
Se agregó: Ana

> 1
Bienvenido a su banco, ingrese su nombre: Carlos
Se agregó: Carlos

> 4
Ingrese el nombre del cliente a buscar: Ana
Cliente encontrado: Ana - Llegó a las 14:25:53

> 2
Atendiendo a: Ana

> 3
Se deshizo atender: Ana
```

---

## Justificación del Diseño

- **Cola:** Simula el comportamiento real de una fila en un banco, donde el orden de llegada determina el orden de atención.
- **Pila:** Permite un mecanismo de "Ctrl+Z", deshaciendo acciones en orden inverso al que fueron realizadas.
- **Búsqueda binaria:** Localiza clientes de forma eficiente al dividir el espacio de búsqueda a la mitad en cada iteración, en lugar de recorrer toda la lista.
