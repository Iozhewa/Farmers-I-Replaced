from t_standard import stepdown, wagon, glove

def charge_up():
	stepdown()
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
def fill_up():
	stepdown()
	for _ in range(get_world_size()):
		for _ in range(get_world_size()):
			move(North)
			wagon()
		move(East)
	for _ in range(3):
		do_a_flip()
	deads = []
	for _ in range(get_world_size()):
		for _ in range(get_world_size()):
			move(North)
			if measure() == None:
				pos = (get_pos_x(), get_pos_y())
				deads.append(pos)
		move(East)
	for (x, y) in deads:
		replacement = None
		while replacement == None:
			stepdown(x, y)
			harvest()
			plant(Entities.Pumpkin)
			while not(can_harvest()):
				if get_entity_type() == Entities.Dead_Pumpkin:
					break
			replacement = measure()
	harvest()
def pump_up(quota=1000):
	while num_items(Items.Pumpkin) < quota:
		fill_up()
		
if __name__ == "__main__":
	charge_up()
	fill_up()