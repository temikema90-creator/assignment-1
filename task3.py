calls_lin = 0
calls_fast = 0

def pow_lin(a, n, m):
    global calls_lin
    calls_lin += 1
    if n == 0:
        return 1 % m
    return (a % m) * pow_lin(a, n - 1, m) % m

def pow_fast(a, n, m):
    global calls_fast
    calls_fast += 1
    if n == 0:
        return 1 % m
    half = pow_fast(a, n // 2, m)
    res = (half * half) % m
    if n % 2 == 1:
        res = (res * (a % m)) % m
    return res

a, n, m = map(int, input().split())
print("fast:", pow_fast(a, n, m), "calls:", calls_fast)
print("lin:", pow_lin(a, n, m), "calls:", calls_lin)