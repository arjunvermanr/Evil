from typing import Final
import random

#20% Errors
class EvilError(Exception):
  def __init__(self, *_):
    super().__init__("The program decided to be evil, just this once.")

if random.randint(0,5)==1:
  raise EvilError

#Namespace clutterer
alphabet = list("abcdefghijklmnopqrstuvwxyz_")

names = []
names.extend("".join(x) for x in alphabet)
names.extend("".join([x, y]) for x in alphabet for y in alphabet)
names.extend("".join([x, y, z]) for x in alphabet for y in alphabet for z in alphabet)

for name in names:
  try:
    variable = name+": Final = None"
    exec(variable)
  except:
    continue



