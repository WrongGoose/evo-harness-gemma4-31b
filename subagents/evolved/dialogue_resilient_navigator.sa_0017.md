# dialogue_resilient_navigator

Navigates to a target coordinate while automatically detecting and clearing any NPC dialogue interruptions encountered along the path.

- kind: looping, at most 50 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

Navigate to coordinate (X, Y), clearing all dialogue encountered along the way.

## Returns when

Current coordinates match the target coordinates (X, Y) and context is 'overworld'.

## Instructions

Your goal is to move the agent to a specific coordinate (X, Y). 
1. Check current position using get_game_state.
2. Determine the next single-step move (Up, Down, Left, Right) to get closer to the target.
3. Execute that single step using press_buttons.
4. Immediately check the state again. If the context has changed to 'dialogue', use press_buttons to press 'A' repeatedly until the context returns to 'overworld'.
5. Do not move in large batches; proceed one step at a time to ensure that dialogue is handled exactly where it is triggered, preventing positional drift or loop resets.
6. If a path is blocked by a wall, use get_map_data to find a detour and update the step-by-step movement.
