def minimax(t, ai, a, b):
    if t >= 20:
        return -1 if ai else 1

    best = -2 if ai else 2

    for i in range(1, 4):
        v = minimax(t+i, not ai, a, b)

        if ai:
            best = max(best, v)
            a = max(a, best)
        else:
            best = min(best, v)
            b = min(b, best)

        if a >= b:
            break

    return best

t = 0

while t < 20:
    t += int(input("Enter move (1-3): "))
    print("Total:", t)

    if t >= 20:
        print("You win")
        break

    m = max(range(1, 4),
            key=lambda i: minimax(t+i, False, -2, 2))

    t += m
    print("AI move:", m, "Total:", t)

    if t >= 20:
        print("AI wins")