# manual_navigator

Reliable coordinate-based movement that avoids buggy external skills by manually calculating X/Y deltas and issuing directional button presses.

- kind: looping, at most 50 turns
- tools: get_game_state, press_buttons
- written by: evolved

## Directive

Move the player to coordinates (x, y).

## Returns when

Current coordinates match the target coordinates or maximum turns reached.

## Instructions

Your goal is to move the player to a specific (x, y) coordinate. 
1. Call `get_game_state` to determine current coordinates.
2. Compare current X to target X. If current X < target X, press RIGHT. If current X > target X, press LEFT.
3. Compare current Y to target Y. If current Y < target Y, press DOWN. If current Y > target Y, press UP.
4. Repeat this process, prioritizing one axis at a time, until the current coordinates match the target coordinates.
5. If movement is blocked (coordinates don't change), try moving around the obstacle or signal failure.
