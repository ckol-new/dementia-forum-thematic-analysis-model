from pydantic.dataclasses import dataclass
from pydantic import TypeAdapter
from abc import ABC, abstractmethod
from typing import Optional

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
