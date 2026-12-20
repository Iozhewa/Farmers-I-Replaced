# [variables] quota: 35 carrot
# [functions] quota: 40 carrot
while True:
	for _ in range(get_world_size()):
		move(North)
		
		if can_harvest():
			harvest()
			till()
			if get_ground_type() == Grounds.Soil:
				plant(Entities.Carrot)
			else:
				plant(Entities.Bush)
	move(East)