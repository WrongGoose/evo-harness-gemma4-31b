"""move_to_coords

Moves the player to specified (x, y) coordinates using BFS pathfinding to avoid obstacles based on map data.

effectiveness: high
"""
import collections

target_x, target_y = args.get('x'), args.get('y')
state = tools['get_game_state']()
pos = state.get('player_position', {})
start_x, start_y = pos.get('x', 0), pos.get('y', 0)

if start_x == target_x and start_y == target_y:
    result = {'arrived': True, 'moves': 0}
else:
    map_data = tools['get_map_data']()
    grid = map_data.get('grid', [])
    rows = len(grid)
    cols = len(grid[0]) if rows > 0 else 0

    queue = collections.deque([(start_x, start_y, [])])
    visited = {(start_x, start_y)}
    path = None

    while queue:
        cx, cy, curr_path = queue.popleft()
        if cx == target_x and cy == target_y:
            path = curr_path
            break

        for dx, dy, btn in [(0, -1, 'UP'), (0, 1, 'DOWN'), (-1, 0, 'LEFT'), (1, 0, 'RIGHT')]:
            nx, ny = cx + dx, cy + dy
            if 0 <= nx < cols and 0 <= ny < rows:
                # Check if the tile is walkable (not a wall '#')
                if grid[ny][nx] != '#' and (nx, ny) not in visited:
                    visited.add((nx, ny))
                    queue.append((nx, ny, curr_path + [btn]))

    if path:
        moves_made = 0
        for btn in path:
            tools['press_buttons'](buttons=[btn], reasoning=f'Pathfinding step {moves_made+1}/{len(path)} to ({target_x}, {target_y})')
            moves_made += 1
        result = {'arrived': True, 'moves': moves_made}
    else:
        result = {'arrived': False, 'moves': 0, 'error': 'No walkable path found'}
