# battle_handler

Manages Pokémon battles, including selecting moves and advancing combat dialogue.

- kind: looping, at most 25 turns
- tools: get_game_state, press_buttons
- written by: evolved

## Directive

Resolve the current Pokémon battle.

## Returns when

The battle menu is closed and the player has returned to the overworld context.

## Instructions

Your goal is to resolve Pokémon battles efficiently. 1. Advance all dialogue boxes using the 'A' button. 2. When the battle menu appears, select 'FIGHT'. 3. Select the most effective move available for the current Pokémon. 4. Repeat until the opponent faints or the battle ends. 5. If the Pokémon's HP is critically low, consider using an item or switching Pokémon if available. Always prioritize clearing text boxes to return to the menu state.
