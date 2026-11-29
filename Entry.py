import os 
import json
import uuid

def print_with_indent(value, indent=0):
    indentation = '\t' * indent
    print(f'{indentation}{value}')
    
class Entry:
    def __init__(self, title, entry_id=None, entries=None, parent=None, completed=False):
        if entries is None:
            entries = []
        if entry_id is None:
            self.id = str(uuid.uuid4())
        else:
            self.id = str(uuid.UUID(entry_id))
        self.title = title
        self.entries = entries
        self.parent = parent
        self.completed = completed
        
    @classmethod   
    def from_json(cls, value):
        if not isinstance(value, dict):
            raise ValueError('Value must be a dictionary')
        if 'title' not in value:
            raise ValueError('key "title" is not available')
        if not isinstance(value['title'], str) or not value['title'].strip():
            raise ValueError('key "title" must be a non-empty str')
        if 'entries' in value and not isinstance(value['entries'], list):
            raise ValueError('if key "entries" is available, it must be a list')
        if 'id' in value and value['id'] is not None and not isinstance(value['id'], str):
            raise ValueError('if key "id" is available, it must be a str')
        if 'completed' in value and not isinstance(value['completed'], bool):
            raise ValueError('key "completed" must be a bool')
            
        
        new_entry = cls(value['title'], entry_id=value.get('id'), completed=value.get('completed', False))
        for item in value.get('entries', []):
            new_entry.add_entry(cls.from_json(item))
        return new_entry
    
    @classmethod
    def load(cls, filename):
        with open(filename, 'r') as f:
            content = json.load(f)
            return cls.from_json(content)
        
    def save(self, path):
        filename = os.path.join(path, f'{self.id}.json')
        with open (filename, 'w') as f:
            json.dump(self.json(), f, indent=4)
    
    def add_entry(self, entry):
        self.entries.append(entry)
        entry.parent = self
        
    def print_entries(self, indent=0):
        print_with_indent(self, indent)
        for entry in self.entries:
            entry.print_entries(indent + 1)
            
    def json(self):
        res = {
            'id': self.id,
            'title': self.title,
            'entries': [entry.json() for entry in self.entries],
            'completed': self.completed
        }
        return res
    
    def __str__(self):
        return self.title
        
    