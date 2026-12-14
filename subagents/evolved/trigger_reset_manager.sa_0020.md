# trigger_reset_manager

Handles the discovery, recovery, and mapping of position-resetting trigger traps.

- kind: looping, at most 20 turns
- tools: press_buttons, get_game_state, run_code, process_memory
- written by: evolved

## Directive

Recover from a position-reset trap and calculate a bypass route avoiding the trigger zone.

## Returns when

Dialogue is cleared, trigger coordinates are blacklisted, and the agent has successfully moved to a position not adjacent to the trigger.

## Instructions

When a trigger-reset is suspected (position shifts significantly after dialogue): 1. Clear all dialogue by pressing the 'A' button repeatedly until the overworld is accessible. 2. Identify the 'trigger tile' by comparing the coordinates just before the reset occurred with the coordinates at the start of the dialogue. 3. Mark the trigger tile and its 4-cardinal neighbors as 'permanent obstacles' in the agent's spatial memory. 4. Use 'run_code' to perform a BFS pathfind from the current recovery position to the target objective, treating all blacklisted trigger tiles as impassable walls. 5. Execute the first segment of this new path to move the agent safely away from the trigger zone.
