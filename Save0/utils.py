from __builtins__ import (
	can_harvest,
	get_world_size,
	get_ground_type,
	harvest,
	till,
	move,
	get_pos_x,
	get_pos_y,
)

from __builtins__ import Grounds,  North, East, West , South

def get_coords():
	return get_pos_x(),get_pos_y()
    
def move_to_coordinate(target_x,target_y):
    curr_x,curr_y = get_coords()
    delta_x = target_x - curr_x
    delta_y = target_y - curr_y
    
    for _ in range(abs(delta_x)):
        if delta_x > 0:
            move(East)
        else:
            move(West)
    for _ in range(abs(delta_y)):
        if delta_y> 0:
            move(North)
        else:
            move(South)

def reset_tile(reset_type):
	if can_harvest():
		harvest()
	if reset_type == Grounds.Grassland:
		if get_ground_type() != Grounds.Grassland:
			till()
	else:
		if get_ground_type() != Grounds.Soil:
			till()


def go_home():
	x,y = get_coords()
	while x != 0:
		move(West)
		x -=1
	while y != 0:
		move(South)
		y -= 1
def is_even(n):
	return n%2 == 0
	
def reset_field(reset_type):
	for j in range(get_world_size()):
		for i in range(get_world_size()):
			reset_tile(reset_type)
			move(East)
		move(North)
	
	go_home()
	#do_a_flip()
	

		