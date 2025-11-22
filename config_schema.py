from pydantic import BaseModel
from typing import List


Array = List[List[float]]
Vector = List[float]


class ConfigSchema(BaseModel):
    coefficient_matrix: Array
    constant_vector: Vector
