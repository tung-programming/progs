import numpy as np
from queue import PriorityQueue

def solve(start, goal):
    q = PriorityQueue()
    q.put((0, start, [start]))
    visited = {start}

    while not q.empty():
        h, s, path = q.get()

        if s == goal:
            return path

        r, c = divmod(s.index(0), 3)

        for x, y in [(0,-1), (0,1), (-1,0), (1,0)]:
            a, b = r+x, c+y

            if 0 <= a < 3 and 0 <= b < 3:
                m = list(s)
                i, j = r*3+c, a*3+b
                m[i], m[j] = m[j], m[i]
                m = tuple(m)

                if m not in visited:
                    visited.add(m)
                    h = sum(x != y for x, y in zip(m, goal))
                    q.put((h, m, path+[m]))

start = (2,8,1,0,4,3,7,6,5)
goal = (1,2,3,8,0,4,7,6,5)

path = solve(start, goal)
if path:
    for s in path:
        print(np.array(s).reshape(3,3))
    print("No of moves:", len(path)-1)
else:
    print("No solution found")