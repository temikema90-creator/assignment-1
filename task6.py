calls = 0
moves = 0
disk3 = 0

def hanoi(n, src, aux, dst, show=True):
    global calls, moves, disk3
    calls += 1

    if n == 0:
        return

    hanoi(n - 1, src, dst, aux, show)

    moves += 1
    if n == 3:
        disk3 += 1
    if show:
        print(f"disk {n}: {src} -> {dst}")

    hanoi(n - 1, aux, src, dst, show)

if __name__ == "__main__":
    n = int(input())
    hanoi(n, "A", "B", "C", show=True)
    print(moves)
    print("calls:", calls)
    print("disk 3 moves:", disk3)