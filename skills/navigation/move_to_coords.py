"""move_to_coords

Moves the player to specified (x, y) coordinates using BFS pathfinding to avoid obstacles and explicit type casting to prevent TypeErrors.

effectiveness: high
"""
import collections

# Explicitly cast arguments to integers to prevent TypeError
target_x = int(args.get('x', 0))
target_y = int(args.get('y', 0))

state = tools['get_game_state']()
pos = state.get('player_position', {})
start_x = int(pos.get('x', 0))
start_y = int(pos.get('y', 0))

map_data = tools['get_map_data']()
grid = map_data.get('grid', [])

def get_path(start, target, grid):
    queue = collections.deque([(start, [])])
    visited = {start}
    while queue:
        (cx, cy), path = queue.popleft()
        if (cx, cy) == target:
            return path
        for dx, dy, btn in [(0, -1, 'UP'), (0, 1, 'DOWN'), (-1, 0, 'LEFT'), (1, 0, 'RIGHT')]:
            nx, ny = cx + dx, cy + dy
            if 0 <= ny < len(grid) and 0 <= nx < len(grid[0]):
                tile = grid[ny][nx]
                # Treat walls, NPCs, and Water as impassable
                if tile not in ['#', 'N', 'W'] and (nx, ny) not in visited:
                    visited.add((nx, ny))
                    queue.append(((nx, ny), path + [btn]))
    return None

path = get_path((start_x, start_y), (target_x, target_y), grid)

if path:
    for btn in path:
        tools['press_buttons'](buttons=[btn], reasoning=f"Moving to ({target_x}, {target_y})")
        # Refresh state to verify arrival
        curr_state = tools['get_game_state']()
        curr_pos = curr_state.get('player_position', {})
        if int(curr_pos.get('x', 0)) == target_x and int(curr_pos.get('y', 0)) == target_y:
            break
    result = {'success': True, 'moves': len(path)}
else:
    result = {'success': False, 'error': 'No walkable path found to target'}
