"""drain_dialogue

Continuously presses A until the dialogue state is completely cleared and control returns to exploration mode.

effectiveness: high
"""
while tools['get_game_state']()['context'] == 'dialogue':
    tools['press_buttons'](buttons=['A'], reasoning='Draining dialogue box to return to exploration mode')
result = True
