"""interact_with_npc_at_coords

Moves to a position adjacent to the target coordinates, faces the target, and presses A to interact.

effectiveness: high
"""
target_x, target_y = args['x'], args['y']
state = tools['get_game_state']()
px, py = state['player_position']
adjacencies = [(target_x, target_y + 1, 'UP'), (target_x, target_y - 1, 'DOWN'), (target_x + 1, target_y, 'LEFT'), (target_x - 1, target_y, 'RIGHT')]
for ax, ay, face in adjacencies:
    dist_x = ax - px
    dist_y = ay - py
    btns = []
    if dist_x > 0: btns += ['RIGHT'] * dist_x
    elif dist_x < 0: btns += ['LEFT'] * abs(dist_x)
    if dist_y > 0: btns += ['DOWN'] * dist_y
    elif dist_y < 0: btns += ['UP'] * abs(dist_y)
    if btns: tools['press_buttons'](buttons=btns, reasoning=f'Moving to adjacency ({ax}, {ay})')
    tools['press_buttons'](buttons=[face, 'A'], reasoning=f'Facing {face} and interacting with NPC at ({target_x}, {target_y})')
    break
result = True
