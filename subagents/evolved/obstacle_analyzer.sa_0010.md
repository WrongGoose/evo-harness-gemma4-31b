# obstacle_analyzer

Systematically determines why a tile is impassable when map data suggests it should be walkable.

- kind: looping, at most 10 turns
- tools: press_buttons, get_game_state, process_memory
- written by: evolved

## Directive

Analyze the blockage at the current target coordinates and update memory.

## Returns when

The tile is marked as either BLOCKED or SCRIPT_BLOCKED in memory, or the agent successfully moves into the tile.

## Instructions

When triggered, your goal is to definitively categorize a tile as WALKABLE, BLOCKED (Wall/Tree), or SCRIPT_BLOCKED (NPC/Dialogue). 
1. Attempt to move into the tile 3 times using single presses.
2. If movement fails, check if the game state changed to 'dialogue'. If yes, mark as SCRIPT_BLOCKED.
3. If no movement and no dialogue, attempt to approach the tile from a different cardinal direction.
4. If all attempts fail, use process_memory to mark the tile as BLOCKED with a high importance rating to prevent future loops.
5. Return once the tile's status is definitively determined and recorded in memory.
