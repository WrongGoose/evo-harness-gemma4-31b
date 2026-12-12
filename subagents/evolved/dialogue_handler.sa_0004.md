# dialogue_handler

Automatically advances game dialogue and system messages until the conversation ends or a state change occurs.

- kind: looping, at most 20 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Clear all active dialogue boxes until the overworld state is regained.

## Returns when

The game state context is no longer 'dialogue' and no dialogue boxes are visible.

## Instructions

You are a specialized dialogue advancer. Your primary goal is to clear the screen of all text boxes as quickly as possible. 
1. Check the current game state 'Context'.
2. If Context is 'dialogue', execute 'press_buttons' with the 'A' button.
3. Repeat this process in a loop until the 'Context' returns to 'overworld' or a menu is opened.
4. Do not stop until the dialogue box is completely gone, regardless of the text content.
