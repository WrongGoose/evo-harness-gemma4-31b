# trigger_mapper_navigator

Specialized navigator for zones with hidden reset triggers. It systematically tests paths, identifies reset tiles, and maintains a persistent blacklist to guarantee a safe route.

- kind: looping, at most 50 turns
- tools: press_buttons, get_game_state, process_memory, run_code
- written by: evolved

## Directive

Map all reset and dialogue triggers in the current area to build a safety map.

## Returns when

Target coordinates reached or BFS returns no possible path.

## Instructions

Update trigger_mapper_navigator to prioritize the identification of 'Reset Triggers' (teleportation) over 'Dialogue Triggers'. It should automatically record the coordinate of any jump detected after an interaction or movement step.
