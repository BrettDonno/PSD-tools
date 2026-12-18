import numpy as np
import numpy.typing as npt
from dataclasses import dataclass
## Core for defining components and signals
@dataclass
class signal:
    x: np npt.ArrayLike
    y: npt.NDArray[np.float64]




def create_signal(x_range, yrange):