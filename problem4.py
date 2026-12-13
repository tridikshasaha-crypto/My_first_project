import os

# specify the directory path (use '.' for current directory)
directory_path = '/new folder'

# get list of files and directories
contents = os.listdir(directory_path)

# print each item
for item in contents:
    print(item)