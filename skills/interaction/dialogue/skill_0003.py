"""drain_dialogue

Repeatedly presses A until the dialogue box is cleared and the agent returns to the overworld state.

effectiveness: high
"""
attempts = 0
while attempts < 20:
    state = tools['get_game_state']()
    if state.get('context') != 'dialogue':
        break
    tools['press_buttons'](buttons=['A'], reasoning='Draining dialogue box')
    attempts += 1
result = 'Dialogue cleared'
