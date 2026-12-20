# [bush] quota: 50 hay
while True:
	move(North)
	if can_harvest():
		harvest()