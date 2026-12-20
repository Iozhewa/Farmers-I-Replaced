# [speed iii] quota: 50 wood, 50 carrot
## h:w:c ratio of 50:100:50
# [import] quota: 80 carrot
## h:w:c ratio of 80:80:80
# [expand iii] quota: 30 wood, 20 carrot
## h:w:c ratio of 20:50:20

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

if __name__ == "__main__":
	#do_a_flip()
	
	goto()
	scythe(20)
	axe(50)
	hoe(20)
	
	#pet_the_piggy()