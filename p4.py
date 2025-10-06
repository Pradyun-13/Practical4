def max_sum_subarray(arr, low, high, constraint):
   
    if low > high:
        return float('-inf')
    if low == high:
        return arr[low] if arr[low] <= constraint else float('-inf')

    mid = (low + high) // 2
    left_sum = max_sum_subarray(arr, low, mid, constraint)
    right_sum = max_sum_subarray(arr, mid + 1, high, constraint)
    cross_sum = find_max_cross_sum(arr, low, mid, high, constraint)

    return max(left_sum, right_sum, cross_sum)


def find_max_cross_sum(arr, low, mid, high, constraint):
   
    left_max = float('-inf')
    sum_left = 0
    for i in range(mid, low - 1, -1):
        sum_left += arr[i]
        if sum_left <= constraint:
            left_max = max(left_max, sum_left)

    
    right_max = float('-inf')
    sum_right = 0
    for i in range(mid + 1, high + 1):
        sum_right += arr[i]
        if sum_right <= constraint:
            right_max = max(right_max, sum_right)

   
    if left_max != float('-inf') and right_max != float('-inf'):
        total = left_max + right_max
        if total <= constraint:
            return total

    
    return max(left_max, right_max)



test_cases = [
    ([2, 1, 3, 4], 5),
    ([2, 2, 2, 2], 4),
    ([1, 5, 2, 3], 5),
    ([6, 7, 8], 5),
    ([1, 2, 3, 2, 1], 5),
    ([1, 1, 1, 1, 1], 4),
    ([4, 2, 3, 1], 5),
    ([], 10),
    ([1, 2, 3], 0)
]

for arr, constraint in test_cases:
    print(f"Array: {arr}, Constraint: {constraint}, Max Subarray Sum: {max_sum_subarray(arr, 0, len(arr) - 1, constraint)}")
