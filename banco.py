from datetime import datetime

class Cliente:
    def __init__(self, nombre, hora_llegada):
        self.nombre = nombre
        self.hora_llegada= hora_llegada

    def __str__(self):
        return f"Cliente: {self.nombre}, Hora de llegada: {self.hora_llegada}"

class Accion:
    def __init__(self, cliente, tipo, hora_inicio):
        self.cliente = cliente
        self.tipo = tipo
        self.hora_inicio = hora_inicio

    def __str__(self):
        return f"Accion: {self.cliente}, Tipo: {self.tipo}, Hora de inicio: {self.hora_inicio}"


class Nodo:
    def __init__(self, cliente):
        self.cliente = cliente
        self.izquierda = None
        self.derecha = None

    def __str__(self):
        return f"Nodo: {self.cliente}"

class ColaClientes:
    def __init__(self):
        self.cola = []
        self.pila = []

######### PROCESOS ##################################
    # Agregar cliente a la fila 
    def agregar_cliente(self, cliente): 
        self.cola.append(cliente)
        accion = Accion(cliente, "Agregar", datetime.now().strftime("%H:%M:%S"))
        self.pila.append(accion)
        print(f"Se agregó: {cliente.nombre}")

    # Atender cliente (FIFO)
    def atender_cliente(self):
        if self.esta_vacia():
            print("No hay clientes en la fila.")
            return None
        cliente = self.cola.pop(0)
        accion = Accion(cliente, "Atender", datetime.now().strftime("%H:%M:%S"))
        self.pila.append(accion)
        print(f"Atendiendo a: {cliente.nombre}")
        return cliente
    
#############################################################

    # Ver primer cliente sin sacarlo
    def ver_primero(self):
        if self.esta_vacia():
            print("No hay clientes en la fila.")
            return None
        return self.cola[0]

    # Ver si la cola está vacía
    def esta_vacia(self):
        return len(self.cola) == 0

    # Mostrar toda la cola
    def mostrar_cola(self):
        if self.esta_vacia():
            print("La fila está vacía.")
        else:
            print("Clientes en la fila:")
            for cliente in self.cola:
                print(f"{cliente.nombre} - Llegó a las {cliente.hora_llegada}")

 ################ PILA #########################################

    #  verificar si la pila esta vacia
    def pila_vacia(self):
        return len(self.pila) == 0
    
    #m mostrar la pila
    def mostrar_pila(self):
        if self.pila_vacia():
            print("La pila está vacía.")
        else:
            print("Clientes en la pila:")
            for accion in self.pila:
                print(f"{accion.tipo}: {accion.cliente.nombre} a las {accion.hora_inicio}")


    # deshacer solo la ultima accion realizada en la cola
    def deshacer_acciones(self):

        if self.pila_vacia():
            print("No hay acciones para deshacer.")
            return
        
        accion = self.pila.pop()                                # con esto se sabe que cliente fue atendido

        if accion.tipo == "Agregar":
            self.cola.pop()
            print(f"Se deshizo agregar: {accion.cliente.nombre}")
        
        elif accion.tipo == "Atender":
            self.cola = [accion.cliente] + self.cola
            print(f"Se deshizo atender: {accion.cliente.nombre}")

 ################ BÚSQUEDA BINARIA #############################

    # Buscar cliente por nombre usando búsqueda binaria
    def buscar_cliente(self, nombre):
        if self.esta_vacia():
            print("No hay clientes en la fila.")
            return None
        
        # Ordenar una copia de la cola por nombre
        cola_ordenada = sorted(self.cola, key=lambda c: c.nombre.lower())
        
        inicio = 0
        fin = len(cola_ordenada) - 1

        while inicio <= fin:
            medio = (inicio + fin) // 2
            nombre_medio = cola_ordenada[medio].nombre.lower()

            if nombre_medio == nombre.lower():
                print(f"Cliente encontrado: {cola_ordenada[medio].nombre} - Llegó a las {cola_ordenada[medio].hora_llegada}")
                return cola_ordenada[medio]
            elif nombre_medio < nombre.lower():
                inicio = medio + 1
            else:
                fin = medio - 1
        
        print(f"Cliente '{nombre}' no encontrado.")
        return None

# llamar a la clase para mostrar sus resultados
cola = ColaClientes()

# menu de opciones
while True:
    print("""
        Bienvenido al sistema
        1. Agregar cliente
        2. Atender cliente
        3. Deshacer última acción realizada
        4. Buscar cliente por nombre
        5. Salir
                """)
    instruccion = input() 

    if instruccion.lower() == "5":
        print("Programa terminado 👋")
        break

    elif instruccion.lower() == "1":
        nombre = input("Bienvenido a su banco, ingrese su nombre: ")
        cliente = Cliente(nombre, datetime.now().strftime("%H:%M:%S"))
        cola.agregar_cliente(cliente)

    elif instruccion.lower() == "2":
        cola.atender_cliente()

    elif instruccion.lower() == "3":
        cola.deshacer_acciones()
        cola.mostrar_pila()

    elif instruccion.lower() == "4":
        nombre = input("Ingrese el nombre del cliente a buscar: ")
        cola.buscar_cliente(nombre)

    else:
        print("Opción no válida, intenta de nuevo.")