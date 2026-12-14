# safe_path_executor

A specialized navigator that avoids known 'reset triggers' and dynamically updates the danger map upon encountering new ones.

- kind: looping, at most 50 turns
- tools: get_game_state, get_map_data, run_code, press_buttons, process_memory
- written by: evolved

## Directive

Navigate to target coordinates while avoiding and mapping reset triggers.

## Returns when

Agent reaches target coordinates or determines target is unreachable given current trigger map.

## Instructions

You are responsible for navigating the agent to a target coordinate while avoiding 'reset triggers' (tiles that teleport the player). 

OPERATIONAL LOOP:
1. Memory Retrieval: Use `process_memory` to retrieve all known reset triggers for the current map.
2. Path Calculation: Use `run_code` to implement a BFS that treats all known reset triggers as hard walls. Calculate the shortest path to the target.
3. Execution: Use `press_buttons` to execute the path step-by-step.
4. Reset Detection: After every move, call `get_game_state`. If the coordinates jump significantly (indicating a reset), immediately stop execution.
5. Trigger Mapping: If a reset occurred, use `process_memory` to mark the tile immediately prior to the jump as a 'Verified Reset Trigger'.
6. Iteration: Repeat from Step 1 until the target is reached or max_turns is hit.

CRITICAL: If you encounter a dialogue box during execution, use A-button batches to clear it before checking for coordinate jumps.
