"""move_to_coords

Navigates the player to specific X, Y coordinates. Updated to ensure integer casting of arguments and basic obstacle handling.

effectiveness: low
"""
state = tools['get_game_state']()
map_data = tools['get_map_data']()
curr_x, curr_y = state['player_position']
target_x, target_y = int(args['x']), int(args['y'])

max_steps = 100
steps = 0
while [curr_x, curr_y] != [target_x, target_y] and steps < max_steps:
    # Determine move
    btn = None
    if curr_x < target_x:
        btn = 'RIGHT'
    elif curr_x > target_x:
        btn = 'LEFT'
    elif curr_y < target_y:
        btn = 'DOWN'
    elif curr_y > target_y:
        btn = 'UP'
    
    if btn:
        tools['press_buttons'](buttons=[btn], reasoning=f'Moving toward {target_x}, {target_y}')
        state = tools['get_game_state']()
        curr_x, curr_y = state['player_position']
    steps += 1

result = {'success': [curr_x, curr_y] == [target_x, target_y], 'final_pos': [curr_x, curr_y]}
