"""robust_bfs_nav

Robust BFS navigation that treats NPCs and signs as obstacles and uses tuples for set operations to avoid hashing errors.

effectiveness: high
"""
import collections
state = tools['get_game_state']()
map_data = tools['get_map_data']()
grid = map_data['grid']
start_pos = state['player_position']
start = (start_pos['x'], start_pos['y'])
target = (args['x'], args['y'])

# Symbols explicitly allowed for movement. 
# # (Wall), N (NPC), ! (Sign) are excluded to treat them as obstacles.
walkable_symbols = {'.', '~', 'I', 'D', 'O', '↓', '←', '→'}

queue = collections.deque([(start, [])])
visited = {start}

result = False
while queue:
    (cx, cy), path = queue.popleft()
    if (cx, cy) == target:
        for move in path:
            tools['press_buttons'](buttons=[move], reasoning=f'Executing BFS path to {target}')
        result = True
        break
    for dx, dy, btn in [(0, -1, 'UP'), (0, 1, 'DOWN'), (-1, 0, 'LEFT'), (1, 0, 'RIGHT')]:
        nx, ny = cx + dx, cy + dy
        if 0 <= ny < len(grid) and 0 <= nx < len(grid[0]):
            tile = grid[ny][nx]
            if tile in walkable_symbols and (nx, ny) not in visited:
                visited.add((nx, ny))
                queue.append(((nx, ny), path + [btn]))
