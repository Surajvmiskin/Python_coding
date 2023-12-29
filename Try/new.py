# # # # def obj(arr):
# # # #     temp = []
# # # #     for elem in arr:
# # # #         if isinstance(elem,int):
# # # #             temp.append("integer")
# # # #         elif isinstance(elem,float):
# # # #             temp.append("float")
# # # #         elif isinstance(elem,str):
# # # #             temp.append("string")
# # # #         else:
# # # #             temp.append("Not a object")

# # # #     return temp

# # # # print(obj([10,"10",10.00]))

# # # def bubble_sort(list_a):
# # #     sorted = False
# # #     indexing_length = len(list_a)-1

# # #     while not sorted:
# # #         sorted = True
# # #         for i in range(0,indexing_length):

# # #             if list_a[i] > list_a[i+1]:
# # #                 sorted = False
# # #                 list_a[i] , list_a[i+1] = list_a[i+1] ,  list_a[i]


# # #     return list_a
# # # print(bubble_sort([4,5,8,3,9]))


# # def selection_sort(arr):
# #     n = len(arr)

# #     for i in range(n):
# #         # Assume the current index is the minimum
# #         min_index = i

# #         # Find the index of the minimum element in the unsorted part
# #         for j in range(i + 1, n):
# #             if arr[j] < arr[min_index]:
# #                 min_index = j

# #         # Swap the found minimum element with the first element
# #         arr[i], arr[min_index] = arr[min_index], arr[i]

# # # Example usage:
# # arr = [13, 46, 24, 5, 20, 9]
# # print("Original array:", arr)
# # selection_sort(arr)
# # print("Sorted array:", arr)

# class base():
#     father = 'Ravi'

#     def displayfathername(self):
#         print(self.fathername)


# class mother(base):
#     mother = 'susan'

#     def displaymothername(self):
#         print(self.mother)


# class child(mother):
#     child = "Mann"

#     def display(self):
#         print(self.father)
#         print(self.mother)
#         print(self.child)


# c1 = child()
# c1.display()

# nums = [2, 3, 4, 2, 2, 3, 2]
# hash = {}
# count = 0
# for num in nums:
#     if num not in hash:
#         hash[num] = nums
#     else:
#         count += 1

# nums = list(hash.keys())
# print(nums)
# print(hash)
# print(count)
# for i in range(0, len(nums)):
#     if i not in hash:
#         hash.add(i)
#     else:
#         count += 1
