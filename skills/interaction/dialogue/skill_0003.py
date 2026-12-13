"""drain_dialogue

Repeatedly presses the A button until the game context is no longer 'dialogue', effectively clearing all text boxes.

effectiveness: high
"""
import time

count = 0
max_attempts = 20
while count < max_attempts:
    state = tools['get_game_state']()
    if state['context'] != 'dialogue':
        break
    tools['press_buttons'](buttons=['A'], reasoning='Draining dialogue... a-button press')
    count += 1

result = {'success': True, 'buttons_pressed': count}
