import os
with os.popen('tasklist') as f:
    file = f.read()
with open('test', 'w') as fi:
    fi.write(file)