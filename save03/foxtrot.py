# [carrots i] quota: 50 wood
# [operators] quota: 150 hay, 10 wood
# [senses] quota: 100 hay
## bush planter commented out
while True:
	for _ in range(get_world_size()):
		move(North)
		if can_harvest():
			harvest()
		#plant(Entities.Bush)
	move(East)