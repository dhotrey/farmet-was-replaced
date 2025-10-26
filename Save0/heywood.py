from utils import reset_field, is_even

from __builtins__ import (
    plant,
    can_harvest,
    get_world_size,
    harvest,
    move,
    get_pos_x,
    get_pos_y,
    num_items,
    # clear,
)

from __builtins__ import Grounds, Entities, North, East, Items


def get_coords():
    return get_pos_x(), get_pos_y()


def make_hay():
    for j in range(get_world_size()):
        for i in range(get_world_size()):
            if can_harvest():
                harvest()
            move(East)
        # move(North)


def make_wood():
    for j in range(get_world_size()):
        for i in range(get_world_size()):
            if can_harvest():
                harvest()
            x, y = get_coords()
            if is_even(x + y):
                plant(Entities.Tree)
            move(East)
        move(North)


def make_hay_and_wood(limit):
    reset_field(Grounds.Grassland)
    # while num_items(Items.Hay) < limit:
    #     make_hay()
    # clear()
    while num_items(Items.Hay) < limit:
        make_wood()
