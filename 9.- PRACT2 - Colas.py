# ============================================
# Implementación de una cola enlazada en Python
# ============================================

# Clase Order: representa un pedido (cliente y cantidad)
class Order:
    def __init__(self, qtty, customer):
        self.customer = customer
        self.qtty = qtty

    def print_info(self):
        print(f"     Customer: {self.customer}")
        print(f"     Quantity: {self.qtty}")
        print("     ------------")


# Clase Node: representa un nodo en la lista enlazada
class Node:
    def __init__(self, info):
        self.info = info
        self.next = None


# Interfaz base de una cola (solo como referencia conceptual)
class QueueInterface:
    def size(self):
        pass

    def is_empty(self):
        pass

    def front(self):
        pass

    def enqueue(self, info):
        pass

    def dequeue(self):
        pass


# Clase Queue: implementación de una cola con lista enlazada
class Queue(QueueInterface):
    def __init__(self):
        self.top = None   # cabeza (donde se extraen los elementos)
        self.tail = None  # cola (donde se insertan los elementos)
        self._size = 0

    def size(self):
        return self._size

    def is_empty(self):
        return self._size == 0

    def front(self):
        if self.is_empty():
            return None
        return self.top.info

    def enqueue(self, info):
        new_node = Node(info)
        if self.is_empty():
            self.top = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node
        self._size += 1

    def dequeue(self):
        if self.is_empty():
            return None
        data = self.top.info
        self.top = self.top.next
        self._size -= 1
        if self.top is None:
            self.tail = None
        return data

    def get_nth(self, pos):
        if pos < 1 or pos > self._size:
            return None
        current = self.top
        for _ in range(1, pos):
            current = current.next
        return current.info

    def print_info(self):
        print("********* QUEUE DUMP *********")
        print(f"   Size: {self._size}")

        node = self.top
        count = 1
        while node is not None:
            print(f"   ** Element {count}")
            if isinstance(node.info, Order):
                node.info.print_info()
            else:
                print(f"     {node.info}")
            node = node.next
            count += 1

        print("******************************")


# ============================================
# Prueba del funcionamiento de la cola
# ============================================
if __name__ == "__main__":
    queue = Queue()

    # Crear pedidos
    o1 = Order(20, "cust1")
    o2 = Order(30, "cust2")
    o3 = Order(40, "cust3")
    o4 = Order(50, "cust4")

    # Encolar pedidos
    queue.enqueue(o1)
    queue.enqueue(o2)
    queue.enqueue(o3)
    queue.enqueue(o4)

    # Mostrar contenido actual
    queue.print_info()

    # Mostrar el primer elemento (sin eliminarlo)
    print("\nFRONT ELEMENT:")
    front = queue.front()
    if front:
        front.print_info()

    # Eliminar el primer elemento
    print("\nDEQUEUE ELEMENT:")
    removed = queue.dequeue()
    if removed:
        removed.print_info()

    # Mostrar nuevamente el estado de la cola
    queue.print_info()

    # Obtener el tercer elemento (sin eliminarlo)
    print("\nGET 3rd ELEMENT:")
    third = queue.get_nth(3)
    if third:
        third.print_info()
    else:
        print("Invalid position!")
