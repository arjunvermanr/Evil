import time, random

while True:
  #Replace some ==s with =s
  code = ""
  with open("your_python_program.py") as victim:
    code = victim.read()
    indices = [i for i in range(len(code)) if code.startswith('==', i)]
    for i in indices:
      if random.randint(1,3)==3:
        code = list(code)
        code[i] = '='
        code = "".join(code)

  with open("your_python_program.py", "w") as victim:
    victim.write(code)

  #Replace some =s with ==s
  code = ""
  with open("your_python_program.py") as victim:
    code = victim.read()
    indices = [i for i in range(len(code)) if code.startswith('=', i)]
    for i in indices:
      if random.randint(1,3)==3:
        code = list(code)
        code[i] = '=='
        code = "".join(code)

  with open("your_python_program.py", "w") as victim:
    victim.write(code)

  #Remove some :s
  code = ""
  with open("your_python_program.py") as victim:
    code = victim.read()
    indices = [i for i in range(len(code)) if code.startswith(':', i)]
    for i in indices:
      if random.randint(1,3)==3:
        code = list(code)
        code[i] = ''
        code = "".join(code)

  with open("your_python_program.py", "w") as victim:
    victim.write(code)

  #Remove some (s and )s
  code = ""
  with open("your_python_program.py") as victim:
    code = victim.read()
    indices = [i for i in range(len(code)) if code.startswith('(', i)]
    for i in indices:
      if random.randint(1,3)==3:
        code = list(code)
        code[i] = ''
        code = "".join(code)
  with open("your_python_program.py", "w") as victim:
    victim.write(code)
    
  code = ""
  with open("your_python_program.py") as victim:
    code = victim.read()
    indices = [i for i in range(len(code)) if code.startswith(')', i)]
    for i in indices:
      if random.randint(1,3)==3:
        code = list(code)
        code[i] = ''
        code = "".join(code)

  with open("your_python_program.py", "w") as victim:
    victim.write(code)


  time.sleep(20)