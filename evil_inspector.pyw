while True:
  a=0
  with open("your_python_program.py") as victim:
    first_line = victim.readline()
    if ("from evil import *" not in first_line) or any(cheat in first_line for cheat in["#", "\'", "\""]):
      a=1
  if a==1:
    new = ""
    with open("your_python_program.py") as victim:
      original = victim.read()
      evil = "from evil import *\n"
      new = evil+original
    with open("your_python_program.py", "w") as victim:
      victim.write(new)