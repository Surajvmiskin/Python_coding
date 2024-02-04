# class Stack():
#     def __init__(self):
#         self.items = []

#     def push(self, item):
#         self.items.append(item)

#     def pop(self):
#         return self.items.pop()

#     def is_empty(self):
#         return self.items == []

#     def peek(self):
#         if not self.is_empty():
#             return self.items[-1]

#     def get_stack(self):
#         return self.items


def reverse_num(num):
    rev = 0

    while num > 0:
        dig = num % 10
        rev = (rev*10)+dig
        num = num // 10

    return rev


print(reverse_num(123))
