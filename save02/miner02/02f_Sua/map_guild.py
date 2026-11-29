from setups import *
from movement import *
from drone_pack import *

def work_map():
	pos = (get_pos_x(), get_pos_y())
	place_hat()
	while True:
		for x in range(get_world_size()-1):
			if x % 2 == 0:
				goto(x+pos[0], pos[1])
			else:
				goto(x+pos[0], pos[1]+2)
			for _ in range(10):
				if get_ground_type() == Grounds.Basalt:
					return
				dig()

def host_map():
	quart = get_world_size() / 4
	place_hat()
	for i in range(4):
		goto(0, quart*i)
		plow()
		spawn_drone(work_map)
	work_map()

directions = {"N": North, "E": East, "S": South, "W": West}
def read_map():
	while num_drones() > 1:
		continue
	spot = measure()
	goto(spot[0], spot[1])
	while get_ground_type() != Grounds.Treasure_Map:
		dig()
	map = measure()
	for step in map:
		if step == "D":
			dig()
		if step in directions:
			move(directions[step])  # TODO: Trim steps
	harvest()

if __name__ == "__main__":
	do_a_flip()
	
	clear()
	host_map()
	read_map()
	harvest()
	
	pet_the_piggy()