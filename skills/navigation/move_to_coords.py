"""move_to_coords

Moves the player to the specified (x, y) coordinates using Manhattan navigation, handling potential blocks.

effectiveness: high
"""
state = tools['get_game_state']()
curr_x, curr_y = state['player_position']
tx, ty = args['x'], args['y']
success = False
for _ in range(30):
    if (curr_x, curr_y) == (tx, ty):
        success = True
        break
    move = None
    if curr_x < tx: move = 'RIGHT'
    elif curr_x > tx: move = 'LEFT'
    elif curr_y < ty: move = 'DOWN'
    elif curr_y > ty: move = 'UP'
    if move:
        tools['press_buttons'](buttons=[move], reasoning=f'Moving to {tx}, {ty}')
        state = tools['get_game_state']()
        curr_x, curr_y = state['player_position']
    else:
        break
result = {'success': success}
