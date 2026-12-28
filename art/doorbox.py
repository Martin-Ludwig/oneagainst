"""The Letterbox at the third hut: the same one, only larger, for the snow of a whole winter lies on top of it."""
import letterbox
from letterbox import MATS, frames

W, H, OX, OY = SIZE = (210, 200, 108, 14)


def draw(p): return letterbox.draw(p | dict(big=1.), SIZE, 1.42)
