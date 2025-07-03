import os
from typing import TypedDict

__all__=[
    "SPRITE",
]
class Sprite(TypedDict):
    background: str
    naveboost: str
    naveleft: str
    naveright: str
    naveup: str
    nuvem1: str
    nuvem2: str
    nuvem3: str
    nuvens4: str
    

SPRITE:Sprite = {}

path = os.path.join("images")

for file in os.listdir(path):
    if not os.path.isdir(os.path.join(path,file)):
        SPRITE['background'] = os.path.join(path, file)
    spritespath = os.path.join(path,"sprites")
    for sprite in os.listdir(spritespath):
        spritepath = os.path.join(spritespath, sprite)
        name, extension = os.path.splitext(sprite)
        SPRITE[name] = spritepath
        #print(SPRITE)
if __name__ == "__main__":
    for s,p in SPRITE.items():
        print(s, p)
    ...
    

