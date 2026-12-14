# pathfinder

Calculates and executes the shortest walkable path from the current position to a target coordinate, avoiding obstacles.

- kind: looping, at most 50 turns
- tools: get_game_state, get_map_data, press_buttons
- written by: evolved

## Directive

Calculate a guaranteed walkable path from the current position to the target coordinates.

## Returns when

Current player coordinates equal the target coordinates.

## Instructions

Find a walkable path between two points. In maze-like areas or when manual ASCII counting fails, the pathfinder MUST use `run_code` to implement a Breadth-First Search (BFS) on the current map data to ensure mathematical accuracy. The pathfinder should return a list of coordinates that the `path_executor` can follow.
