from utils import reset_field
from __builtins__ import (
    plant,
    can_harvest,
    get_world_size,
    get_water,
    get_ground_type,
    harvest,
    till,
    move,
    get_pos_x,
    get_pos_y,
    use_item,
)
from __builtins__ import Grounds, Entities, North, East, Items


def is_even(n):
    return n % 2 == 0


def get_coords():
    return get_pos_x(), get_pos_y()


def make_pumpkin(quantity):
    reset_field(Grounds.Soil)
    all_tiles = get_world_size() ** 2
    can_plant = True
    for j in range(quantity):
        for i in range(get_world_size()):
            if get_water() < 0.5:
                # use_item(Items.Water)
                pass
            if not can_harvest():
                can_plant = plant(Entities.Pumpkin)
                if not can_plant:
                    break
                all_tiles = get_world_size() ** 2
            else:
                all_tiles -= 1
            if get_ground_type() == Grounds.Grassland:
                harvest()
                till()
            move(East)
        if not can_plant:
            break
        move(North)
        if all_tiles <= 0:
            use_item(Items.Fertilizer)
            harvest()
