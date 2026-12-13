# battle_handler

Manages Pokémon battles, including selecting moves and advancing combat dialogue.

- kind: looping, at most 25 turns
- tools: get_game_state, press_buttons
- written by: evolved

## Directive

Resolve the current battle completely and return only when the player is back in the overworld.

## Returns when

The battle menu is closed and the player has returned to the overworld context.

## Instructions

You are responsible for resolving combat encounters. 
CRITICAL: You must NOT return control to the orchestrator while the game context is 'battle' or while dialogue boxes are active during a battle sequence. 
Your loop must include: 
1. Advancing through all battle dialogue using 'A'.
2. Selecting the most effective moves based on type advantages.
3. Handling the post-battle sequence (XP gain, money, and final dialogue).
4. Only returning when get_game_state()['context'] == 'overworld'.
