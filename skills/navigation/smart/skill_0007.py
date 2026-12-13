"""bfs_move

Moves the player to target coordinates using a Breadth-First Search (BFS) to find the shortest path, accounting for walls and ledges.

effectiveness: high
"""
import collections

map_data = tools['get_map_data']()
grid = map_data['grid']
start = tuple(map_data['player'])
end = (args['x'], args['y'])

queue = collections.deque([(start, [])])
visited = {start}

# Directions: (dx, dy, button)
moves = [(0, -1, 'UP'), (0, 1, 'DOWN'), (-1, 0, 'LEFT'), (1, 0, 'RIGHT')]

path_buttons = []
found = False

while queue:
    (cx, cy), path = queue.popleft()
    if (cx, cy) == end:
        path_buttons = path
        found = True
        break
    
    for dx, dy, btn in moves:
        nx, ny = cx + dx, cy + dy
        if 0 <= nx < len(grid[0]) and 0 <= ny < len(grid):
            tile = grid[ny][nx]
            # Wall check
            if tile == '#': continue
            # Ledge check: Cannot move UP into a ledge (↓)
            if btn == 'UP' and tile == '↓': continue
            
            if (nx, ny) not in visited:
                visited.add((nx, ny))
                queue.append(((nx, ny), path + [btn]))

if found:
    tools['press_buttons'](buttons=path_buttons, reasoning=f'BFS path to {end}')
    result = {'success': True, 'path': path_buttons}
else:
    result = {'success': False, 'error': 'No path found'}
