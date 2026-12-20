from tools import goto, stepdown

def scythe():
	if can_harvest():
		harvest()
	if get_ground_type() != Grounds.Grassland:
		till()
def scissors():
	scythe()
	plant(Entities.Bush)
def hoe():
	if can_harvest():
		harvest()
	if get_ground_type() != Grounds.Soil:
		till()
	plant(Entities.Carrot)
def axe():
	if can_harvest():
		harvest()
	if get_ground_type() != Grounds.Grassland:
		till()
	tile = get_pos_x() + get_pos_y()
	if tile % 2 == 0:
		plant(Entities.Bush)
	else:
		plant(Entities.Tree)
def glove():
	if can_harvest():
		harvest()
	if get_ground_type() != Grounds.Soil:
		till()
	plant(Entities.Sunflower)

# "Farm [item] with these [conditions], achieving [quota]"
def template(item=Items.Hay, conditions=scythe, quota=100):
	goto()
	while num_items(item) < quota:
		for _ in range(get_world_size()):
			for _ in range(get_world_size()):
				move(North)
				conditions()
				if num_items(item) >= quota:
					break
			move(East)
			if num_items(item) >= quota:
				break

def charge_up():
	goto()
	petals = []
	for _ in range(get_world_size()):
		for _ in range(get_world_size()):
			move(North)
			glove()
			petal = (measure(), get_pos_x(), get_pos_y())
			petals.append(petal)
		move(East)
	for i in range(0, (15-7)+1):
		for (count, x, y) in petals:
			if count == 15-i:
				stepdown(x, y)
				while not(can_harvest()):
					continue
				harvest()
	
if __name__ == "__main__":
	charge_up()