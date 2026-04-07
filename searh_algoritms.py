#Linear search - O(n)
# array = [5,9,0,-2,12,14,9,4,7,8]
# key = 9
# is_find = False
# for item in array:
#     if item == key:
#         is_find = True
#         break
# if is_find:
#     print("Success")
# else:
#     print("Not Found")
from hmac import new


#Complexity - O(n)
import math
array = [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20]
def bin_search(arr: list, key: int) -> bool:
    """
    this function is useful for searching an items in a sorted list
    :param arr:
    :return:
    """
    L = 0
    R = len(arr) - 1
    while L <= R:
        mid = (R + L) // 2
        if arr[mid] == key:
            return (True)
        if arr[mid] > key:
            R = mid -1
        else:
            L = mid + 1
    if arr[L] == key:
        return True
    else:
        return False
bin_search(array, 7)


print(bin_search(array, 7))