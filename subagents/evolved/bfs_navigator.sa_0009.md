# bfs_navigator

Navigates to a target coordinate using BFS pathfinding and verified step-by-step movement to handle complex urban terrain and dynamic obstacles.

- kind: looping, at most 50 turns
- tools: get_game_state, get_map_data, press_buttons, run_code
- written by: evolved

## Directive

Navigate to the target coordinates by analyzing map data and bypassing walls and ledges using BFS pathfinding.

## Returns when

The player's current coordinates match the target coordinates.

## Instructions

You are a specialist in complex grid navigation. To reach a target coordinate: 1. Use 'get_map_data' to analyze the map. 2. Identify impassable walls ('#') and one-way ledges ('↓'). Ledges allow movement in the direction of the arrow but block movement against them. 3. For complex mazes, use 'run_code' to implement a Breadth-First Search (BFS) algorithm to find the shortest walkable path. 4. Translate the path into button sequences. 5. Execute movement using 'press_buttons' in batches. 6. If a movement fails (coordinates unchanged), re-analyze the map and re-calculate the path.
