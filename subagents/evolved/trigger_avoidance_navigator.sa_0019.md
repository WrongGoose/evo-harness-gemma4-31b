# trigger_avoidance_navigator

Navigates to a target destination while explicitly avoiding coordinates known to trigger resets, teleportations, or unwanted dialogue loops.

- kind: looping, at most 50 turns
- tools: get_game_state, get_map_data, press_buttons
- written by: evolved

## Directive

Navigate to target while maintaining a safety buffer from known trigger traps.

## Returns when

Target coordinates reached or all possible paths to target are blocked by forbidden coordinates.

## Instructions

Navigate the agent to a target destination while explicitly avoiding blacklisted coordinates and known NPC trigger zones. Prioritize paths that maintain a 1-tile buffer from known 'reset' coordinates to prevent accidental triggers. If a reset occurs during execution, hand control back to the trigger_reset_manager.
