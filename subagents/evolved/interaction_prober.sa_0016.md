# interaction_prober

Specialized handler for problematic warps, doors, or NPCs that require specific approach angles or interaction sequences to trigger.

- kind: looping, at most 15 turns
- tools: press_buttons, get_game_state, get_map_data
- written by: evolved

## Directive

Attempt to trigger the warp/door at the specified coordinates by testing all approach directions.

## Returns when

The game state location or context changes (success), or all 4 approach directions have been exhausted (failure).

## Instructions

When a warp or door fails to trigger (e.g., player is on the correct coordinate but the state doesn't change), this subagent must systematically test all 4 approach directions (UP, DOWN, LEFT, RIGHT) and interaction combinations. 
1. Move to an adjacent tile.
2. Move back onto the target tile facing the interaction point.
3. Press 'A'.
4. If the coordinate remains the same but the state doesn't transition, the subagent should conclude that the tile is either blocked or requires a different layer/condition. 
5. Log each attempted direction to avoid repetition.
