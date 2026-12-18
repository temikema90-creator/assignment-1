calls = 0

def digit_sum(n, b):
    global calls
    calls += 1
    if n < 0:
        n = -n
    if n == 0:
        return 0
    return n % b + digit_sum(n // b, b)

n = int(input())
b = int(input())
print(digit_sum(n, b))
print("calls:", calls)