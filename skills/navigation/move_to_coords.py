"""move_to_coords

Standard movement to coordinates; currently bypassed by the agent in favor of manual batching due to lack of per-step verification.

effectiveness: low
"""
tx, ty = args['x'], args['y']
state = tools['get_game_state']()
cx, cy = state['player_position']
# Move X
while cx != tx:
    btn = ['RIGHT'] if tx > cx else ['LEFT']
    tools['press_buttons'](buttons=btn, reasoning=f'Moving to X {tx}')
    new_pos = tools['get_game_state']()['player_position']
    if new_pos == (cx, cy):
        result = f'Blocked at ({cx}, {cy}) while moving X'
        break
    cx, cy = new_pos
if 'Blocked' not in str(result if 'result' in locals() else ''):
    # Move Y
    while cy != ty:
        btn = ['DOWN'] if ty > cy else ['UP']
        tools['press_buttons'](buttons=btn, reasoning=f'Moving to Y {ty}')
        new_pos = tools['get_game_state']()['player_position']
        if new_pos == (cx, cy):
            result = f'Blocked at ({cx}, {cy}) while moving Y'
            break
        cx, cy = new_pos
    if 'Blocked' not in str(result if 'result' in locals() else ''):
        result = 'Reached target'
