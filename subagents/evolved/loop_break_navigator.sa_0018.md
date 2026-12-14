# loop_break_navigator

Analyzes trajectories to identify coordinates that trigger position resets and finds alternative paths that avoid these 'trap' zones.

- kind: looping, at most 30 turns
- tools: process_trajectory_history, get_map_data, press_buttons, replan_objectives
- written by: evolved

## Directive

Identify and avoid coordinates causing position resets to break the current loop and reach the objective.

## Returns when

Objective reached or a path is found that successfully bypasses the identified reset triggers.

## Instructions

1. Analyze the recent trajectory history to identify 'Reset Events': instances where the agent transitions from 'dialogue' context back to 'overworld' and experiences a sudden, non-sequential change in coordinates.
2. Identify the exact coordinate where the dialogue was triggered (the 'Trap Coordinate').
3. Create a temporary blacklist of all identified Trap Coordinates.
4. Use get_map_data to identify a path to the objective that does not pass through any blacklisted coordinates, even if the path is longer or seems less efficient.
5. If a 'verified' route is known but contains a Trap Coordinate, explicitly mark it as 'Invalidated' and search for a new alternative.
6. Execute the movement to the objective, monitoring for new resets. If a new reset occurs, add the new trigger to the blacklist and recalculate.
