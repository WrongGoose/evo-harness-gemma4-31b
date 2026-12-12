"""move_to_coords

Navigates the player to the specified x, y coordinates using axis-aligned movement.

effectiveness: high
"""
state = tools['get_game_state']()
curr_x, curr_y = state['player_position']
# Cast arguments to int to prevent TypeError
tx, ty = int(args['x']), int(args['y'])
btns = []
if tx > curr_x: btns += ['RIGHT'] * (tx - curr_x)
elif tx < curr_x: btns += ['LEFT'] * (curr_x - tx)
if ty > curr_y: btns += ['DOWN'] * (ty - curr_y)
elif ty < curr_y: btns += ['UP'] * (curr_y - ty)
if btns:
    tools['press_buttons'](buttons=btns, reasoning=f'Moving from {curr_x, curr_y} to {tx, ty}')
result = {'success': True}
