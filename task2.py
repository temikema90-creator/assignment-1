calls = 0

def find_max(arr, i=0):
    global calls
    calls += 1
    if i == len(arr) - 1:
        return arr[i]
    m = find_max(arr, i + 1)
    return arr[i] if arr[i] > m else m

n = int(input())
arr = list(map(int, input().split()))
print(find_max(arr))
print("calls:", calls)