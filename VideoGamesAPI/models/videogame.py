from typing import Annotated

from pydantic import BaseModel, Field, SecretStr


# This is a MODEL class for videogames - it helps us MODEL videogame data.
# Modeling data is a great way to help pass data around the app or through HTTP

# We're using a library called Pydantic to help us do all this

class VideoGame(BaseModel):
    # This field must be greater than 0
    id: Annotated[int, Field(gt=0)]
    # This field must be between 1 and 30 characters
    title: Annotated[str, Field(min_length=1, max_length=30)]
    # This field must exist
    developer: Annotated[str, Field(min_length=1)]
    # This field is A SECRET! We don't want it to be returned as raw text
    secret_code: Annotated[SecretStr, Field()] = None # None makes this field optional!

    # id: int
    # title: str
    # developer: str
    # secret_code: int