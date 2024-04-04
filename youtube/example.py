
# def removeDuplicates(nums):

#     index = 1
#     occurance = 1

#     for i in range(1, len(nums)):
#         if nums[i] == nums[i-1]:
#             occurance += 1
#         else:
#             occurance = 1

#         if occurance <= 2:
#             nums[index] = nums[i]
#             index += 1
#     return index
# print(removeDuplicates([1, 1, 1, 2, 2, 3, 3]))


def bubbleSort(arr):
    n = len(arr)
    # Your code goes here.
    for i in range(0, n-1):
        for j in range(i+1, n-1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
    return arr


print(bubbleSort([6, 5, 4, 3, 2, 1]))
