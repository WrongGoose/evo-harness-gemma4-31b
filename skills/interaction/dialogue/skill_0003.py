"""drain_dialogue

Repeatedly presses A to clear all active dialogue boxes until the game returns to exploration mode.

effectiveness: high
"""
max_attempts = 50
for i in range(max_attempts):
    state = tools['get_game_state']()
    if state.get('context') != 'dialogue':
        break
    tools['press_buttons'](buttons=['A'], reasoning=f'Draining dialogue step {i+1}')
result = {'success': True}
