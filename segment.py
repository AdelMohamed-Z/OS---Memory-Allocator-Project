class Segment:
    def __init__(self, name, size):
        self.name = name          
        self.size = size         
        self.base_address = None  

    def __repr__(self):
        return f"Segment(Name: {self.name}, Size: {self.size}, Base: {self.base_address})"