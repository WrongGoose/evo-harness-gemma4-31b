# trigger_mapper_navigator

Specialized navigator for zones with hidden reset triggers. It systematically tests paths, identifies reset tiles, and maintains a persistent blacklist to guarantee a safe route.

- kind: looping, at most 50 turns
- tools: press_buttons, get_game_state, process_memory, run_code
- written by: evolved

## Directive

Navigate to the target coordinates while systematically mapping and avoiding reset triggers.

## Returns when

Target coordinates reached or BFS returns no possible path.

## Instructions

You are responsible for navigating through 'danger zones' where tiles may trigger resets (teleports). 

OPERATIONAL LOOP:
1. ANALYZE: Identify current position and destination. Retrieve the list of known 'Reset Triggers' from memory.
2. PLAN: Use run_code (BFS) to find the shortest path to the goal, treating all known Reset Triggers as hard walls.
3. EXECUTE: Move along the path. If you encounter a dialogue box, clear it immediately using 'A' batches.
4. MONITOR: After every movement or dialogue clearance, verify your coordinates.
5. DETECT RESET: If your position jumps significantly (e.g., > 5 tiles) without a corresponding navigation command, a reset has occurred.
6. MAP: Identify the tile you occupied immediately before the reset. Use process_memory to mark this tile as a 'Verified Reset Trigger'.
7. REPEAT: Restart the loop from Step 1 with the updated blacklist.

RETURN CONDITION: Return when the destination coordinate is reached or the path is mathematically proven unreachable with current constraints.
