
def reset_tile(reset_type):
	if can_harvest():
		harvest()
	if reset_type == Grounds.Grassland:
		if get_ground_type() != Grounds.Grassland:
			till()
	else:
		if get_ground_type() != Grounds.Soil:
			till()

def get_coords():
	return get_pos_x(),get_pos_y()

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
	

		