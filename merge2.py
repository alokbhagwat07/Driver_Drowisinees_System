arr = [1,2,3,5,6,7,9,8]

def mergeso(left_arr, right_arr):
    res = []
    i, j = 0, 0

    while i < len(left_arr) and j < len(right_arr):
        if left_arr[i] < right_arr[j]:
            res.append(left_arr[i])
            i += 1
        else:
            res.append(right_arr[j])
            j += 1

    while i < len(left_arr):
        res.append(left_arr[i])
        i += 1

    while j < len(right_arr):
        res.append(right_arr[j])
        j += 1

    return res


def merge_arr(arr):
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left_arr = arr[:mid]
    right_arr = arr[mid:]

    left_arr = merge_arr(left_arr)
    right_arr = merge_arr(right_arr)

    return mergeso(left_arr, right_arr)   # ✅ FIXED


arr = merge_arr(arr)   # ✅ store result
print(arr)