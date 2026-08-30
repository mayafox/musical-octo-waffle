#!/bin/env python3

import dataclasses

@dataclasses.dataclass
class Window:
    name: str 
    state: str = dataclasses.field(init=False, default='closed')
    def __init__(self, name):
        self.name = name
        return
    def change_state(self):
        if self.state == 'closed':
            self.state = 'open'
        else:
            self.state = 'closed'
        print(f'{self.name} is now {self.state}')
        return
