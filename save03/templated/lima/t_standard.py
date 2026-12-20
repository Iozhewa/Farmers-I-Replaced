def stepdown(x=0, y=0):
	while x != get_pos_x():
		move(West)
	while y != get_pos_y():
		move(South)
		
def prep(planting=False, seed=Entities.Bush, ground=Grounds.Grassland):
	if can_harvest():
		harvest()
	if get_ground_type() != ground:
		till()
	if planting:
		plant(seed)
def scythe():
	prep()
def scissors():
	prep(True)
def hoe():
	prep(True, Entities.Carrot, Grounds.Soil)
def axe():
	tile = get_pos_x() + get_pos_y()
	if tile % 2 == 0:
		prep(True, Entities.Bush)
	else:
		prep(True, Entities.Tree)
def glove():
	prep(True, Entities.Sunflower, Grounds.Soil)
def wagon():
	prep(True, Entities.Pumpkin, Grounds.Soil)

# "Farm [item] with these [conditions], achieving [quota]"
def template(quota=1000, item=Items.Hay, conditions=scythe):
	stepdown()
	while num_items(item) < quota:
		for _ in range(get_world_size()):
			for _ in range(get_world_size()):
				move(North)
				conditions()
				use_item(Items.Water) # attempting universal water refactor
				if num_items(item) >= quota:
					break
			move(East)
			if num_items(item) >= quota:
				break