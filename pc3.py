class Resource:
    def __init__(self, resource_id, title, resource_type, tags=None):
        self.id = resource_id
        self.title = title
        self.type = resource_type
        self.tags = tags or []


class Library:
    def __init__(self):
        self.resources = []

    def add(self, res):
        self.resources.append(res)
    
    def search_by_tag(self, tag):
        return [r for r in self.resources if tag in r.tags]

    def filter_by_type(self, resource_type):
        return [r for r in self.resources if r.type == resource_type]


# Example
lib = Library()
r1 = Resource('R001', 'Intro to OOP', 'video', ['oop', 'python'])
lib.add(r1)

print([r.title for r in lib.search_by_tag('oop')])
