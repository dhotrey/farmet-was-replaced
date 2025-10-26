from utils import reset_field, move_to_coordinate
from __builtins__ import (
    plant,
    can_harvest,
    get_world_size,
    move,
    get_pos_x,
    get_pos_y,
    harvest,
)
from __builtins__ import Grounds, Entities, North, East


def is_even(n):
    return n % 2 == 0


def get_coords():
    return get_pos_x(), get_pos_y()


def make_pumpkin(qty):
    reset_field(Grounds.Soil)
    healthy_pumpkins = []
    unhealthy_pumpkins = []
    world_size = get_world_size()
    # phase 1: plant all pumpkins
    for i in range(world_size):
        for j in range(world_size):
            plant(Entities.Pumpkin)
            move(East)
        move(North)

    # phase 2: Scanning
    move_to_coordinate(0, 0)
    for i in range(world_size):
        for j in range(world_size):
            if can_harvest():
                healthy_pumpkins.append((i, j))
            else:
                unhealthy_pumpkins.append((i, j))
                plant(Entities.Pumpkin)
            move(East)
        move(North)

    # phase 3: re-planting and harvesting
    while len(unhealthy_pumpkins) != 0:
        y, x = unhealthy_pumpkins.pop(0)
        move_to_coordinate(x, y)
        if not can_harvest():
            plant(Entities.Pumpkin)
            unhealthy_pumpkins.append((y, x))

    for i in range(2):
        print("fin execution")
    harvest()
    move_to_coordinate(0, 0)
