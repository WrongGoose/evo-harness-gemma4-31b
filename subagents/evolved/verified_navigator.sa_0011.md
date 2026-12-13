# verified_navigator

Moves the player to a target coordinate using small, verified movement batches to ensure precision and detect obstacles immediately.

- kind: looping, at most 50 turns
- tools: press_buttons, get_game_state, process_memory
- written by: evolved

## Directive

Navigate to target coordinates (X, Y) using verified movements.

## Returns when

Player reaches the target coordinates or the target is confirmed unreachable.

## Instructions

Your goal is to move the player from their current position to a target (X, Y) coordinate with high reliability. 

1. Plan a path to the target using the map data.
2. Execute movement in small batches (maximum 2 button presses per action).
3. After every batch, call `get_game_state` to verify the actual resulting position.
4. If the position does not match the expectation, identify the blocking coordinate, record it as an obstacle in memory using `process_memory`, and recalculate the path.
5. If you encounter a script block (dialogue), clear the dialogue and treat the tile as blocked.
6. Continue this process until the target is reached or it is determined that the target is unreachable.
