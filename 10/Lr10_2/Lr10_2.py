import os
import shutil

source = os.path.expanduser("~/Documents")
dest = os.path.join(source, "DOCS")
if not os.path.exists(dest):
    os.mkdir(dest)
for file in os.listdir(source):
    if file.endswith(".doc"):
        shutil.copy(os.path.join(source, file), os.path.join(dest, file))
print("Виконано")
