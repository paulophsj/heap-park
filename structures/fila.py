# Fila (FIFO) implementada com lista encadeada.
# front = frente (de onde sai), rear = fim (onde entra).
# enqueue e dequeue são O(1), pois guardamos as duas pontas.


class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class Queue:
    def __init__(self, capacity=10):
        self.front = None
        self.rear = None
        self.length = 0
        self.capacity = capacity   # regra do parque: no máximo 10 pessoas

    # Add an element to the rear of the queue
    def enqueue(self, data):
        if self.isFull():
            return False

        new_node = Node(data)

        # If the queue is empty, front and rear are the new node
        if self.rear is None:
            self.front = self.rear = new_node
        else:
            self.rear.next = new_node
            self.rear = new_node

        self.length += 1
        return True

    # Remove and return the element at the front of the queue
    def dequeue(self):
        if self.isEmpty():
            return None

        temp = self.front
        self.front = temp.next
        self.length -= 1

        # If the queue became empty, rear must be None too
        if self.front is None:
            self.rear = None

        return temp.data

    # Look at the front element without removing it
    def peek(self):
        if self.isEmpty():
            return None
        return self.front.data

    def isEmpty(self):
        return self.length == 0

    def isFull(self):
        return self.length >= self.capacity

    def size(self):
        return self.length

    # Walk from front to rear (used to draw the queue)
    def __iter__(self):
        temp = self.front
        while temp:
            yield temp.data
            temp = temp.next

    def printQueue(self):
        print(" <- ".join(str(item) for item in self))


if __name__ == "__main__":
    q = Queue()

    q.enqueue("A")
    q.enqueue("B")
    q.enqueue("C")

    print("Queue: ", end="")
    q.printQueue()

    print("Dequeue:", q.dequeue())
    print("Peek:", q.peek())
    print("isEmpty:", q.isEmpty())
    print("Size:", q.size())
