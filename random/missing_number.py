def solution(A):
    if len(A) == 0:
        return 1

    a_set = set(A)
    sorted_list_a = list(a_set)

    for i in range(len(sorted_list_a)):
        if sorted_list_a[i] != i + 1:
            return i + 1

    return len(sorted_list_a) + 1


arr = [1, 3, 6, 4, 1, 2]
# arr = [1, 3, 6, 4, 5, 2]
# arr = []
print(solution(arr))
