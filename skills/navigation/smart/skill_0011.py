"""robust_bfs_nav

Calculates the shortest path to target coordinates using BFS and executes movement in small batches to allow for battle interruptions and environment changes.

effectiveness: high
"""
import collections
state = tools['get_game_state']()
map_data = tools['get_map_data']()
cx, cy = state['player_position']
tx, ty = args['x'], args['y']
grid = map_data['grid']
rows = len(grid)
cols = len(grid[0]) if rows > 0 else 0

queue = collections.deque([(cx, cy, [])])
visited = {(cx, cy)}
final_path = []
found = False
while queue:
    x, y, p = queue.popleft()
    if (x, y) == (tx, ty):
        final_path = p
        found = True
        break
    for dx, dy, btn in [(0, -1, 'UP'), (0, 1, 'DOWN'), (-1, 0, 'LEFT'), (1, 0, 'RIGHT')]:
        nx, ny = x + dx, y + dy
        if 0 <= nx < cols and 0 <= ny < rows:
            tile = grid[ny][nx]
            if tile in ('.', '~', 'D', 'I', '?', 'O', '!', '↓', '←', '→') and (nx, ny) not in visited:
                visited.add((nx, ny))
                queue.append((nx, ny, p + [btn]))

if found:
    batch_size = 10
    for i in range(0, len(final_path), batch_size):
        batch = final_path[i:i+batch_size]
        tools['press_buttons'](buttons=batch, reasoning=f"Executing BFS path segment {i//batch_size + 1}")
        current = tools['get_game_state']()
        if current['context'] != 'overworld':
            result = {"success": False, "error": "Interrupted by non-overworld event", "path_completed": i}
            break
    else:
        result = {"success": True, "final_pos": (tx, ty)}
else:
    result = {"success": False, "error": "No walkable path found to target"}
