"""move_to_coords

Moves the player to the specified (x, y) coordinates with movement verification and basic obstacle recovery.

effectiveness: low
"""
target_x, target_y = args.get('x'), args.get('y')
max_moves = 60
moves_made = 0
last_pos = None
stuck_count = 0

for _ in range(max_moves):
    state = tools['get_game_state']()
    pos = state.get('player_position', {})
    px, py = pos.get('x', 0), pos.get('y', 0)

    if px == target_x and py == target_y:
        break

    if last_pos == (px, py):
        stuck_count += 1
        if stuck_count >= 3:
            # Recovery: try moving in a perpendicular direction to bypass obstacles
            if px != target_x:
                btn = 'UP' if py < target_y else 'DOWN'
            else:
                btn = 'LEFT' if px > target_x else 'RIGHT'
            stuck_count = 0
        else:
            # Try the primary intended direction again
            if px < target_x: btn = 'RIGHT'
            elif px > target_x: btn = 'LEFT'
            elif py < target_y: btn = 'DOWN'
            elif py > target_y: btn = 'UP'
            else: btn = 'UP'
    else:
        stuck_count = 0

    last_pos = (px, py)

    if stuck_count == 0:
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
