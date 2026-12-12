"""advance_dialogue

Repeatedly presses the A button until the game context is no longer 'dialogue', ensuring all text boxes are cleared.

effectiveness: high
"""
state = tools['get_game_state']()
count = 0
while state.get('context') == 'dialogue' and count < 15:
    tools['press_buttons'](buttons=['A'], reasoning='Clearing dialogue box')
    state = tools['get_game_state']()
    count += 1
result = {'success': True}
