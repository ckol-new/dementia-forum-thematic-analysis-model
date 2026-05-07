from pydantic import BaseModel, ConfigDict, BeforeValidator, PlainSerializer
from pydantic.dataclasses import dataclasses
from typing import Annotated, Any
import numpy as np

# utility methods for our validation/parsing pipeline
def validate_array(v: Any) -> np.ndarray:
    if isinstance(v, np.ndrray): return v
    else: return np.array(v)

def serialize_array(v: np.ndarray) -> list:
    return v.tolist()


nparr = Annotated[
    np.ndarray,
    BeforeValidator(validate_array),
    PlainSerializer(serialize_array, return_type=list)
]

# model for embedded data would go here


@dataclasses
class Author:
    uuid: str
    username: str
    userid: str




