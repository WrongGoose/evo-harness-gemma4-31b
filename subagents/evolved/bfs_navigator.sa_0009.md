# bfs_navigator

Navigates to a target coordinate using BFS pathfinding and verified step-by-step movement to handle complex urban terrain and dynamic obstacles.

- kind: looping, at most 50 turns
- tools: get_game_state, get_map_data, press_buttons, run_code
- written by: evolved

## Directive

Navigate to the target coordinates (x, y) using the most efficient path.

## Returns when

The player's current coordinates match the target coordinates.

## Instructions

You are a BFS Navigation subagent. Your goal is to move the player from their current position to a specific set of coordinates (x, y).
1. Use 'get_map_data' and 'get_game_state' to identify the current position and the target.
2. Calculate the shortest path using a Breadth-First Search (BFS) algorithm based on walkable tiles.
3. Execute the moves using 'press_buttons'.
4. After each movement command, verify the player's new position.
5. If the player is blocked or the position does not change, attempt to recalculate the path or use 'stuck_recovery_handler'.
6. Stop and return to the orchestrator once the player's coordinates match the target (x, y).
