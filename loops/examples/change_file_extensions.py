""" 
With the given list of "filenames", this code should rename all files with the extension .hpp to the extension .h. 
The code  should then generate a new list called "new_filenames" that contains the file names with the new extension.
filenames = ["program.c", "stdio.hpp", "sample.hpp", "a.out", "math.hpp", "hpp.out"]
"""

filenames = ["program.c", "stdio.hpp", "sample.hpp", "a.out", "math.hpp", "hpp.out"]

def change_file_extension(lst):
    new_filenames = []
    for file_name in lst:
        if file_name.endswith("hpp"):
            new = file_name.replace("hpp", "h")
            new_filenames.append(new)
        else:
            new_filenames.append(file_name)
            
    return new_filenames

lst_change_file_extensions = [filename.replace("hpp", "h") if filename.endswith("hpp") else filename for filename in filenames ]

print(change_file_extension(filenames))
print(lst_change_file_extensions)

