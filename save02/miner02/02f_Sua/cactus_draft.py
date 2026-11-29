from movement import goto
from setups import *

mid = get_world_size() / 2
def sol_1():
	goto(mid, mid)
	plow()
	plant(Entities.Cactus)
	while not(can_harvest()):
		use_item(Items.Water)
	harvest()
	
def sort():
	for dir in {North, East}:
		if measure(dir) == None:
			continue
		if min(measure(), measure(dir)) == measure(dir):
			swap(dir)
	for dir in {South, West}:
		if measure(dir) == None:
			continue
		if max(measure(), measure(dir)) == measure(dir):
			swap(dir)


def sol_n(n=2):  # Decent for 2x2-8x8
	for x in range(n):
		for y in range(n):
			goto(x, y)
			plow()
			plant(Entities.Cactus)
			while not(can_harvest()):
				use_item(Items.Water)
	for _ in range(n-2):
		for x in range(n):
			for y in range(n):
				goto(x, y)
				sort()
		do_a_flip()
	harvest()

if __name__ == "__main__":
	do_a_flip()
	for i in range(2, 8):
		sol_n(i)
	pet_the_piggy()