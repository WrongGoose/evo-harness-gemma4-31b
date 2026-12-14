"""clear_dialogue

Completely clears all active dialogue boxes by pressing A repeatedly until the game context returns to overworld.

effectiveness: high
"""
while True:
    state = tools['get_game_state']()
    if state['context'] != 'dialogue':
        break
    tools['press_buttons'](buttons=['A'], reasoning='Draining dialogue to restore control')
result = state
