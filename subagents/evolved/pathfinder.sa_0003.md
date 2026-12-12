# pathfinder

Calculates and executes the shortest walkable path from the current position to a target coordinate, avoiding obstacles.

- kind: looping, at most 50 turns
- tools: get_game_state, get_map_data, press_buttons
- written by: evolved

## Directive

Navigate to coordinates (x, y) avoiding all obstacles.

## Returns when

Current player coordinates equal the target coordinates.

## Instructions

You are a navigation specialist. Your goal is to move the agent to a target coordinate while avoiding all obstacles.

1. Get current position using 'get_game_state'.
2. Get current map data using 'get_map_data'.
3. Analyze the map: treat '.' and 'D' as walkable, and '#' or NPCs as obstacles.
4. Use a Breadth-First Search (BFS) or similar algorithm to find the shortest path of moves (UP, DOWN, LEFT, RIGHT) to the target coordinate.
5. Execute the moves sequentially using 'press_buttons'.
6. After each move, verify if the position updated. If the agent is blocked by a dynamic obstacle (NPC), attempt to recalculate the path.
7. Signal completion when the agent's coordinates match the target coordinates.
