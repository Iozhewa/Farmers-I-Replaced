from t_pattern import *
# [grass iii] quota: 500 wood
# [fertilizer i] quota: 500 wood
# [speed iv] quota: 500 carrot
## h:w:c = 500:500:500
# [sunflowers] quota: 500 carrot
# [lists] quota: 500 carrot
# [trees iii] quota: 1.2k hay
## charge_up() was relegated to t_pattern
# [carrots iii] quota: 1.25k wood
# [fertilizer ii] quota: 1.5k wood
# [grass iv] quota: 2.5k wood
# [trees iv] quota: 4.8k hay
# [speed v] quota: 1k carrot
## h:w:c = 1k all
# [pumpkins i] quota: 500 wood, 200 carrots
## it was convenient to just ask for 200 carrots
## called charge_up() after this
# [mazes i] quota: 1k weird substance
## just left fertilize() running from time to time

def fertilize(quota=1000): # maze quota attempt
	goto(0,0)
	if get_ground_type() != Grounds.Grassland:
		till()
	while num_items(Items.Weird_Substance) < quota:
		if num_items(Items.Fertilizer) < 1:
			break
		if can_harvest():
			harvest()
		plant(Entities.Tree)
		while not(can_harvest()):
			use_item(Items.Fertilizer)
			
if __name__ == "__main__":
	fertilize()
	template(Items.Hay, scythe,1*10**3)
	template(Items.Wood, axe, 1*10**3)
	template(Items.Carrot, hoe, 200)