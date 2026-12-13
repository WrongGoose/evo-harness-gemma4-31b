"""drain_dialogue

Automatically presses the A button until all dialogue in the current sequence is cleared and the player returns to the overworld.

effectiveness: high
"""
while True:
    state = tools['get_game_state']()
    if state['context'] != 'dialogue':
        break
    tools['press_buttons'](buttons=['A'], reasoning='Draining dialogue sequence')
result = 'Dialogue fully drained'
