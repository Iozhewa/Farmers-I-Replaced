from t_standard import *
from t_extended import *

# [timing] quota: 1k pumpkin
## h:w:c = 1k all, then spam fill_up()
# [expand v] quota: 1k pumpkin
# [pumpkins ii] quota: 1k carrots
# [pumpkins iii] quota: 4k carrots
# [dictionaries] quota: 2.5k pumpkins

if __name__ == "__main__":
	template(2.5*1000)
	template(2.5*1000, Items.Wood, axe)
	template(2.5*1000, Items.Carrot, hoe)
	charge_up()
	pump_up(2.5*1000)