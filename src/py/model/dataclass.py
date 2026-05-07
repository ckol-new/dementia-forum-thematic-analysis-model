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

class Author:
    def __init__(self, username: str, user_id: str):
        self.username = username
        self.user_id = user_id

class Content(ABC):
    ...
    

