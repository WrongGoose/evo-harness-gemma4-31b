"""move_to_coords

Moves the player to the specified (x, y) coordinates using BFS for obstacle avoidance and shortest-path navigation.

effectiveness: high
"""
import collections
state = tools['get_game_state']()
start = tuple(state['player_position'])
target = (args['x'], args['y'])
map_data = tools['get_map_data']()
grid = map_data['grid']

def is_walkable(x, y):
    if 0 <= y < len(grid) and 0 <= x < len(grid[0]):
        cell = grid[y][x]
        if cell == '#': return False
        for obj in map_data.get('objects', []):
            if obj.get('position') == [x, y]: return False
        return True
    return False

queue = collections.deque([(start, [])])
visited = {start}
found_path = None

while queue:
    (cx, cy), path = queue.popleft()
    if (cx, cy) == target:
        found_path = path
        break
    for dx, dy, btn in [(0, -1, 'UP'), (0, 1, 'DOWN'), (-1, 0, 'LEFT'), (1, 0, 'RIGHT')]:
        nx, ny = cx + dx, cy + dy
        if is_walkable(nx, ny) and (nx, ny) not in visited:
            visited.add((nx, ny))
            queue.append(((nx, ny), path + [btn]))

if found_path:
    for btn in found_path:
        tools['press_buttons'](buttons=[btn], reasoning=f'Executing BFS path step to {target}')
    result = {'arrived': True, 'moves': len(found_path)}
else:
    result = {'arrived': False, 'moves': 0, 'error': 'No walkable path found'}
