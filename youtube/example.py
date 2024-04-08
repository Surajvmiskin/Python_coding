
# # def removeDuplicates(nums):

# #     index = 1
# #     occurance = 1

# #     for i in range(1, len(nums)):
# #         if nums[i] == nums[i-1]:
# #             occurance += 1
# #         else:
# #             occurance = 1

# #         if occurance <= 2:
# #             nums[index] = nums[i]
# #             index += 1
# #     return index
# # print(removeDuplicates([1, 1, 1, 2, 2, 3, 3]))


# def bubbleSort(arr):
#     n = len(arr)
#     # Your code goes here.
#     for i in range(0, n-1):
#         for j in range(i+1, n-1):
#             if arr[j] > arr[j+1]:
#                 arr[j], arr[j+1] = arr[j+1], arr[j]
#     return arr


# print(bubbleSort([6, 5, 4, 3, 2, 1]))


def calculateMaximisedSum(arr1, arr2, n):
    arr1.sort()  # Sort arr1 in ascending order
    arr2.sort()  # Sort arr2 in ascending order
    max_sum = 0

    for i in range(n):
        # Add the absolute difference of corresponding elements
        max_sum += abs(arr1[i] - arr2[i])

        # For the last index, no need to calculate the second part
        if i < n - 1:
            max_sum += abs(arr1[i + 1] - arr2[i])

    return max_sum


# Example usage:
test_cases = int(input("Enter number of test cases: "))
for _ in range(test_cases):
    n = int(input())
    arr1 = list(map(int, input().split()))
    arr2 = list(map(int, input().split()))
    result = calculateMaximisedSum(arr1, arr2, n)
    print(result)
