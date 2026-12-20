def goto(x=0, y=0):
	if x == get_pos_x() and y == get_pos_y():
		return
	if x < get_pos_x():
		move(East)
	if x > get_pos_x():
		move(West)
	if y < get_pos_y():
		move(North)
	if y > get_pos_y():
		move(South)
	goto(x, y)

def stepdown(x=0, y=0): # refactor -k
	while x != get_pos_x():
		move(West)
	while y != get_pos_y():
		move(South)

def scythe(quota=100):
	goto()
	while num_items(Items.Hay) < quota:
		for _ in range(get_world_size()):
			for _ in range(get_world_size()):
				move(North)
				if can_harvest():
					harvest()
				if get_ground_type() != Grounds.Grassland:
					till()
			move(East)

def axe(quota=100):
	goto()
	while num_items(Items.Wood) < quota:
		for _ in range(get_world_size()):
			for _ in range(get_world_size()):
				move(North)
				if can_harvest():
					harvest()
				if get_ground_type() != Grounds.Grassland:
					till()
				plant(Entities.Bush)
			move(East)

def hoe(quota=100):
	goto()
	while num_items(Items.Carrot) < quota:
		for _ in range(get_world_size()):
			for _ in range(get_world_size()):
				move(North)
				if can_harvest():
					harvest()
				if get_ground_type() != Grounds.Soil:
					till()
				plant(Entities.Carrot)
			move(East)

			