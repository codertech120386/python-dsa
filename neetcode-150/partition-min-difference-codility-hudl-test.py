def can_partition(A, max_diff):
    # This function checks if we can partition the array into 3 groups
    # such that each group has a difference between the largest and smallest <= max_diff
    group_count = 1  # Start with the first group
    min_val = A[0]
    max_val = A[0]

    for i in range(1, len(A)):
        min_val = min(min_val, A[i])
        max_val = max(max_val, A[i])

        # If the current difference exceeds max_diff, we need to start a new group
        if max_val - min_val > max_diff:
            group_count += 1
            min_val = A[i]
            max_val = A[i]

        # If more than 3 groups are needed, it's not possible
        if group_count > 3:
            return False

    return True


def minimize_max_difference(A):
    # Sort the array first
    A.sort()

    # Binary search on the answer
    low, high = 0, max(A) - min(A)
    result = high

    while low <= high:
        mid = (low + high) // 2

        # Check if we can partition the array with max_diff <= mid
        if can_partition(A, mid):
            result = mid  # Update the result to the current feasible max_diff
            high = mid - 1  # Try to find a smaller maximum difference
        else:
            low = mid + 1  # Try a larger maximum difference

    return result


# Example usage
A = [11, 5, 3, 12, 6, 8, 1, 7, 4]
# A = [4, 5, 7, 10, 10, 12, 12, 12]
# A = [5, 10, 10, 5, 5]
# A = [i for i in range(3, 100000)]
result = minimize_max_difference(A)
print("The minimum possible maximum difference is:", result)
