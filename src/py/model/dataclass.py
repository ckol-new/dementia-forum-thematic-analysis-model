from pydantic.dataclasses import dataclass
from pydantic import TypeAdapter
from abc import ABC, abstractmethod
from typing import Optional
# now using pydantic.dataclasses as the main dataclass
# data validation will be accomplished by pydantic, BaseModel for embeddings.

# no functionality in the data classes, they just encapsulate data

# note that all dataclasses have unique uuid that exist separate from memory address 
# (cause they are constnalty changing with serialization) and separate from content, because I want object
# identity to remain constant as their contents change. So a unique identifier will be assigned.
# this is for every individual item: i.e. Authors, and Content (comment or post)

# author dataclass
@dataclass
class Author:
    uuid: str
    username: str
    userid: str

@dataclass
class Metadata:
    uuid: str
    url: str
    author: Author
    forum_origin: str

@dataclass
class Content(ABC):
    content: str
    metadata: Metadata

@dataclass
class Comment(Content):
    comments: Optional[list[Content]] = None

@dataclass
class Post(Content):
    title: str
    comments: Optional[list[Content]] = None
