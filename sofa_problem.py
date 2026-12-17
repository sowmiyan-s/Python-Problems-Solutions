from collections import deque

def read_input():
    import sys
    data = sys.stdin.read().strip().splitlines()
    M, N = map(int, data[0].split())
    g = []
    for i in range(1, M+1):
        row = data[i].split()
        if len(row) != N:
            
            row = list(data[i].strip())
        g.append(row)
    return M, N, g

def normalize(a, b):
    return tuple(sorted([a, b]))

def neighbors(M, N, grid, a, b):
   
    (r1, c1), (r2, c2) = a, b
   
    def ok(r, c):
        return 0 <= r < M and 0 <= c < N and grid[r][c] != 'H'
  
    horizontal = (r1 == r2 and abs(c1 - c2) == 1)
    vertical   = (c1 == c2 and abs(r1 - r2) == 1)

  
    for dr, dc in [(-1,0),(1,0),(0,-1),(0,1)]:
        na = (r1+dr, c1+dc)
        nb = (r2+dr, c2+dc)
        if ok(*na) and ok(*nb):
            yield normalize(na, nb)

  
    def square_clear(r_top, c_left):
        if not (0 <= r_top < M-1 and 0 <= c_left < N-1):
            return False
        for rr in (r_top, r_top+1):
            for cc in (c_left, c_left+1):
                if grid[rr][cc] == 'H':
                    return False
        return True

    if horizontal:
        
        if c2 < c1: (r1, c1), (r2, c2) = (r2, c2), (r1, c1)
        r, c = r1, c1
       
        if r-1 >= 0 and square_clear(r-1, c):
            
            yield normalize((r-1, c),   (r, c))
            yield normalize((r-1, c+1), (r, c+1))
        
        if r+1 < M and square_clear(r, c):
            yield normalize((r, c),     (r+1, c))
            yield normalize((r, c+1),   (r+1, c+1))

    if vertical:
        
        if r2 < r1: (r1, c1), (r2, c2) = (r2, c2), (r1, c1)
        r, c = r1, c1
        
        if c-1 >= 0 and square_clear(r, c-1):
            yield normalize((r, c-1),   (r, c))
            yield normalize((r+1, c-1), (r+1, c))
        
        if c+1 < N and square_clear(r, c):
            yield normalize((r, c),     (r, c+1))
            yield normalize((r+1, c),   (r+1, c+1))

def solve():
    M, N, grid = read_input()
    s_cells, S_cells = [], []
    for r in range(M):
        for c in range(N):
            if grid[r][c] == 's':
                s_cells.append((r,c))
            elif grid[r][c] == 'S':
                S_cells.append((r,c))
    
    if len(s_cells) != 2 or len(S_cells) != 2:
        print("Impossible")
        return

    
    def adjacent(p, q):
        return (p[0]==q[0] and abs(p[1]-q[1])==1) or (p[1]==q[1] and abs(p[0]-q[0])==1)
    if not adjacent(*s_cells) or not adjacent(*S_cells):
        print("Impossible")
        return

    start = normalize(*s_cells)
    goal  = set(S_cells)  

    dq = deque([(start, 0)])
    seen = {start}
    def is_goal(state):
        return set(state) == goal

    if is_goal(start):
        print(0); return

    while dq:
        state, dist = dq.popleft()
        for nxt in neighbors(M, N, grid, *state):
            if nxt in seen:
                continue
            seen.add(nxt)
            if is_goal(nxt):
                print(dist+1)
                return
            dq.append((nxt, dist+1))
    print("Impossible")

if __name__ == "__main__":
    solve()
