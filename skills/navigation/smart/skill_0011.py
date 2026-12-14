"""robust_bfs_nav

Standard BFS navigation; ineffective in areas with invisible reset triggers as it cannot avoid specific walkable tiles.

effectiveness: low
"""
import collections
state = tools['get_game_state']()
map_data = tools['get_map_data']()
grid = map_data['grid']
start = state['player_position']
target = (args['x'], args['y'])

queue = collections.deque([(start, [])])
visited = {start}

while queue:
    (cx, cy), path = queue.popleft()
    if (cx, cy) == target:
        for move in path:
            # Fixed concatenation error by using f-string
            tools['press_buttons'](buttons=[move], reasoning=f'Moving to {target}')
        result = True
        break
    for dx, dy, btn in [(0, -1, 'UP'), (0, 1, 'DOWN'), (-1, 0, 'LEFT'), (1, 0, 'RIGHT')]:
        nx, ny = cx + dx, cy + dy
        if 0 <= ny < len(grid) and 0 <= nx < len(grid[0]) and grid[ny][nx] != '#' and (nx, ny) not in visited:
            visited.add((nx, ny))
            queue.append(((nx, ny), path + [btn]))
else:
    result = False
