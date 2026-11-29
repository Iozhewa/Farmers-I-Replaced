from movement import goto

def setup(pure=False):
	if pure:
		clear()
	change_hat(Hats.Dinosaur_Hat)

toggle = {North: South, East: West, West: East, South: North}
def tailPredicate():
	triggers = []
	for dir in {North, East, South, West}:
		if get_entity_type(dir) == Entities.Dinosaur:
			triggers.append(dir)
	return len(triggers) > 2 or toggle[triggers[0]] in triggers
def wallPredicate():
	front = North
	for dir in toggle:
		if get_entity_type(dir) == Entities.Dinosaur:
			front = toggle[dir]
	return not(can_move(front))

def step(x=0, y=0):
	pos = (get_pos_x(), get_pos_y())
	if x < pos[0]:
		if not(wallPredicate()):
			return
		move(West)
	if pos[0] < x:
		if not(wallPredicate()):
			return
		move(East)
	if y < pos[1]:
		if not(wallPredicate()):
			return
		move(South)
	if pos[1] < y:
		if not(wallPredicate()):
			return
		move(North)
	if pos == (x, y) or tailPredicate():
		return
	step(x, y)

def travel(stuck=False):
	while True:
		if measure() == None:
			print("Setup failure")
			return
		nx, ny = measure()
		step(nx, ny)
		#print(measure())
		if tailPredicate() or wallPredicate():
			do_a_flip()
			return

def work(quota=5*10**4):
	while num_items(Items.Bone) < quota:
		if num_items(Items.Cactus) < 1:
			print("Exhausted input")
			change_hat(Hats.Straw_Hat)
			return
		change_hat(Hats.Dinosaur_Hat)
		setup()
		travel()
		change_hat(Hats.Straw_Hat)	

if __name__ == "__main__":
	change_hat(Hats.Straw_Hat)
	setup()
	travel()
	change_hat(Hats.Bamboo_Hat)