# # def obj(arr):
# #     temp = []
# #     for elem in arr:
# #         if isinstance(elem,int):
# #             temp.append("integer")
# #         elif isinstance(elem,float):
# #             temp.append("float")
# #         elif isinstance(elem,str):
# #             temp.append("string")
# #         else:
# #             temp.append("Not a object")

# #     return temp
    
# # print(obj([10,"10",10.00]))

# def bubble_sort(list_a):
#     sorted = False
#     indexing_length = len(list_a)-1

#     while not sorted:
#         sorted = True
#         for i in range(0,indexing_length):
            
#             if list_a[i] > list_a[i+1]:
#                 sorted = False
#                 list_a[i] , list_a[i+1] = list_a[i+1] ,  list_a[i]
                

#     return list_a
# print(bubble_sort([4,5,8,3,9]))


def selection_sort(arr):
    n = len(arr)

    for i in range(n):
        # Assume the current index is the minimum
        min_index = i

        # Find the index of the minimum element in the unsorted part
        for j in range(i + 1, n):
            if arr[j] < arr[min_index]:
                min_index = j

        # Swap the found minimum element with the first element
        arr[i], arr[min_index] = arr[min_index], arr[i]

# Example usage:
arr = [13, 46, 24, 5, 20, 9]
print("Original array:", arr)
selection_sort(arr)
print("Sorted array:", arr)