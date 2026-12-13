# smart_navigator

A looping navigator that moves toward a target coordinate one step at a time, verifying position changes to detect collisions and dynamically routing around obstacles.

- kind: looping, at most 40 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

Navigate to coordinates (X, Y) using dynamic collision detection.

## Returns when

Current coordinates match target coordinates or target is determined unreachable after exhaustive probing.

## Instructions

Your goal is to move the player to a specific (X, Y) coordinate. 
1. Determine the cardinal direction needed to reach the target.
2. Press the button for that direction ONCE.
3. Call get_game_state to verify the coordinates actually changed.
4. If the coordinates did NOT change (collision), try an alternative orthogonal direction (e.g., if moving RIGHT was blocked, try UP or DOWN).
5. Continue this 'probe-and-move' cycle until the target coordinates are reached or you have tried all viable directions.
6. Avoid long sequences of button presses; verify every single step to prevent getting stuck in loops.
