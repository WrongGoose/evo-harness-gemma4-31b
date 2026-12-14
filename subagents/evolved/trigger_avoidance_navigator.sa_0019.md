# trigger_avoidance_navigator

Navigates to a target destination while explicitly avoiding coordinates known to trigger resets, teleportations, or unwanted dialogue loops.

- kind: looping, at most 50 turns
- tools: get_game_state, get_map_data, press_buttons
- written by: evolved

## Directive

Navigate to target while strictly avoiding all verified reset triggers.

## Returns when

Target coordinates reached or all possible paths to target are blocked by forbidden coordinates.

## Instructions

Enhanced to specifically integrate with the trigger_mapper_navigator's memory. When navigating, you must treat any tile marked as a 'Verified Reset Trigger' in memory as an impassable wall. If a path is blocked by such triggers, you must trigger a replan or hand over control to the trigger_mapper_navigator for systematic exploration.
