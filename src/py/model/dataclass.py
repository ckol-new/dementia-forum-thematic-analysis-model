from abc import ABC, abstractmethod
import json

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

    # methods for serialization/deserialization
    @classmethod
    def from_dict(cls, data):
        ...
    def to_dict(self):
        ...

    @classmethod
    def __eq__(self, other):
        if not isinstance(other, Metadata): return False
        return (
            self.id == other.id and
            self.url == other.url and
            self.title == other.title and
            self.date == other.date and
            self.author == other.author and
            self.origin == other.origin
        )

# Author class holds data around the author of a given post
class Author:
    def __init__(self, username: str, user_id: str):
        self.username = username
        self.user_id = user_id

    # methods for serialization/deserialization
    @classmethod
    def from_dict(cls, data):
        ...
    def to_dict(self):
        ...

    @classmethod
    def __eq__(self, other):
        if not isinstance(other, Author): return False
        return (
            self.username == other.username and
            self.user_id == other.user_id
        )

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

# post data class holds all data around an individual post
# contains all comments it has
# serializable/deserializable to/from json
class Post(Content):
    def __init__(self, uuid, content, metadata: Metadata, comments: list[Comment]):
        super().__init__(uuid, content, metadata)
        self.comments = comments

    # abstract method for saving the object to json format
    @classmethod
    def from_dict(cls, data):
        ...
    def to_dict(self):
        ...

    @classmethod
    def __eq__(self, other):
        if not isinstance(other, Post): return False
        else: return (
            self.uuid == other.uuid and 
            self.content == other.content and
            self.metadata == other.Metadata and
            self.comments == other.comments
        )
        


# comment data class holds all data around an individual post
# contains reference to post (or comment) it belongs to, as well as all comments on it
# serializable/deserializable to/from json
class Comment(Content):
    def __init__(self, uuid, content, metadata: Metadata, post_uuid, comments: [Comment]):
        super().__init__(uuid, content, metadata)
        self.post_uuid = post_uuid
        self.comments = comments

    # abstract method for saving the object to json format
    @classmethod
    def from_dict(cls, data):
        ...
    def to_dict(self):
        ...

    @classmethod
    def __eq__(self, other):
        if not isinstance(other, Comment): return False
        else: return (
            self.uuid == other.uuid and 
            self.content == other.content and
            self.metadata == other.Metadata and
            self.self.post_uuid == other.self.post_uuid and
            self.comments == other.comments
        )