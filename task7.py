calls = 0

def climb_ways(n):
    global calls
    calls += 1

    if n < 0:
        return 0
    if n == 0:
        return 1

    return climb_ways(n - 1) + climb_ways(n - 2) + climb_ways(n - 3)

if __name__ == "__main__":
    n = int(input())
    calls = 0
    ans = climb_ways(n)
    print(ans)
    print("calls:", calls)