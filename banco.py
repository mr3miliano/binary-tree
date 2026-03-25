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