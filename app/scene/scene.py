from app.render.cube import Cube
from app.render.axes import WorldAxes, RotationAxes
from app.render.grid import Grid


class Scene:
    def __init__(self):
        self.cube = Cube()
        self.world_axes = WorldAxes()
        self.rotation_axes = RotationAxes()
        self.grid = Grid()

    def draw(self, renderer,
             angle_x: float, angle_y: float, angle_z: float,
             rotation_mode: int,
             show_grid: bool, show_world_axes: bool, show_rotation_axes: bool):
        self.cube.rotation[:] = [angle_x, angle_y, angle_z]

        if show_grid:
            self.grid.draw(renderer)
        if show_world_axes:
            self.world_axes.draw(renderer)
        if show_rotation_axes and rotation_mode > 0:
            self.rotation_axes.draw(renderer, rotation_mode, self.cube.model_matrix)
        self.cube.draw(renderer)
