"""move_to_coords

Moves the player to the specified (x, y) coordinates using basic axis-aligned movement.

effectiveness: medium
"""
target_x, target_y = args.get('x'), args.get('y')
max_moves = 50
moves_made = 0
last_pos = None

for _ in range(max_moves):
    state = tools['get_game_state']()
    pos = state.get('player_position', {})
    px, py = pos.get('x', 0), pos.get('y', 0)

    if px == target_x and py == target_y:
        break

    last_pos = (px, py)

    if px < target_x:
        btn = 'RIGHT'
    elif px > target_x:
        btn = 'LEFT'
    elif py < target_y:
        btn = 'DOWN'
    elif py > target_y:
        btn = 'UP'
    else:
        break

    tools['press_buttons'](buttons=[btn], reasoning=f'Step {moves_made}: moving to ({target_x},{target_y})')
    moves_made += 1

result = {'arrived': (px == target_x and py == target_y), 'moves': moves_made}
