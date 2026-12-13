import random

class enviroment: # This is the container holding all of the other objects that collects and reports all data, might use matplotlib to show it at some point
    def __init__(self, goobers: int, glumbers: int, flumbits: int):
        self.running = False
        self.LivingGoobers = [goober() for _ in range(goobers)]
        self.LivingGlumbers = [glumber() for _ in range(glumbers)]
        self.LivingFlumbits = [flumbit() for _ in range(flumbits)]
        self.DeadGoobers = []
        self.DeadGlumbers = []
        self.DeadFlumbits = []
    
    def __iter__(self):
        for i in self.LivingGoobers:
            yield i
        for i in self.LivingGlumbers:
            yield i
        for i in self.LivingFlumbits:
            yield i

class goober: # These are omnivorous life forms that eat plants and flumbits
    def __init__(self):
        self.alive = True

class glumber: # These are carnivorous life forms that eat goobers
    def __init__(self):
        self.alive = True

class flumbit: # These are parasitic life forms that feed on glumbers
    def __init__(self):
        self.alive = True