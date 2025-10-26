from heywood import make_hay_and_wood
from Carrots import make_carrots
from Pumpkin import make_pumpkin

target_qty = 4000
target_hay = target_qty * 4
target_wood = target_qty * 4
target_carrots = target_qty * 2

while True:
	# if num_items(Items.Hay) < target_hay or num_items(Items.Wood) < target_wood:
	# 	make_hay_and_wood(target_hay)
	# if num_items(Items.Carrot) < target_carrots:
	# 	make_carrots(target_carrots)

	make_pumpkin(target_qty)
