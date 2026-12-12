# interaction_handler

Handles interacting with NPCs or objects, including automatic pivoting if an interaction fails from the current position.

- kind: looping, at most 15 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

Interact with the object at the specified coordinates, pivoting if necessary.

## Returns when

The interaction is successful (e.g., context switches to 'dialogue' or the target object's state changes).

## Instructions

Your goal is to successfully interact with a target object or NPC at specific coordinates. 1. Move to a tile adjacent to the target. 2. Press 'A'. 3. Verify if the interaction was successful (e.g., context changed to 'dialogue', or game state changed). 4. If the interaction fails (no change in state), move to a different adjacent tile (trying North, South, East, West in sequence) and press 'A' again. 5. Continue until the interaction is successful or all adjacent tiles have been attempted.
