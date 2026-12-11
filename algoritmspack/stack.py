
class Stack:

    def __init__(self):
        self.items = []

    def push(self, item):
        self.items.append(item)

    def pop(self):
        if len(self.items) == 0:
            raise IndexError('Стек пуст')

        return self.items.pop()

    def peek(self):
        if len(self.items) == 0:
            raise IndexError('Стек пуст')

        return self.items[-1]

    def __len__(self):
        return len(self.items)

    def __bool__(self):
        return bool(self.items)
        

