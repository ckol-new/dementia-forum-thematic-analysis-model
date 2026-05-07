from abc import ABC, abstractmethod


# meta data class is for all meta data regarding content, whether it is a post or a comment
# tracking data to re-access source of content from website directly
#TODO de-identification for data security
class Metadata:
    def __init__(self, id: str, url: str, title: str, date: str, author: Author, origin: str):
        self.id = id
        self.url = url
        self.title = title
        self.date = date
        self.origin = origin

# Author class holds data around the author of a given post
class Author:
    def __init__(self, username: str, user_id: str):
        self.username = username
        self.user_id = user_id

# Content base class is abstract, and holds all common state and behavior of Post and Comment subclasses
class Content(ABC):
    def __init__(self, uuid, content, metadata: Metadata):
        self.uuid = uuid
        self.content = content
        self.metadata = metadata

    # class method for loading object from json data storage; currently abstract cause it is different for different subclasses
    @abstractmethod
    def from_dict(cls, data):
        ...
    
    # abstract method for saving the object to json format
    @abstractmethod
    def to_dict(self):
        ...

    @ abstractmethod
    def __eq__(self, other):
        ...

class Post(Content):
    def __init__(self, uuid, content, metadata: Metadata, comments: [Comment]):
        super().__init__(uuid, content, metadata)
        self.comments = comments

    @classmethod
    def from_dict(cls, data):
        ...
    def to_dict(self):
        ...


class Comment(Content):
    def __init__(self, uuid, content, metadata: Metadata, post_uuid, comments: [Comment]):
        super().__init__(uuid, content, metadata)
        self.post_uuid = post_uuid
        self.comments = comments

    @classmethod
    def from_dict(cls, data):
        ...
    def to_dict(self):
        ...
