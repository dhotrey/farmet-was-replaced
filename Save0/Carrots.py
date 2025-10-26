from utils import reset_field
from __builtins__ import plant, can_harvest, get_world_size, harvest, move, num_items

from __builtins__ import Grounds, Entities, North, East, Items


def make_carrots(count):
    reset_field(Grounds.Soil)
    can_plant = True
    while num_items(Items.Carrot) < count:
        for i in range(get_world_size()):
            if can_harvest():
                harvest()
                can_plant = plant(Entities.Carrot)
                if not can_plant:
                    break
            else:
                can_plant = plant(Entities.Carrot)
                if not can_plant:
                    break
            move(East)
        if not can_plant:
            break
        move(North)
