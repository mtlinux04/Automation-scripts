import os
import shutil

template = {
    'config': ('keys.cfg', 'main-user.cfg', 'places-def.cfg', 'places-user.cfg', 'save-user.cfg', 'spacecraft.cfg'),
    'export': [],
    'screenshots': ('scr00000.png', 'scr00001.png'),
    'system': []
}

curr = 'C:\\Users\\kondr\\Desktop\\0980e_Test'
dest = 'C:\\Users\\kondr\\Desktop\\0980e_Test\\locations\\test'

if not os.path.exists(dest):
    os.makedirs(dest)

def copy_files_to_directory(path):
    for key in template:
        # If destination path is not exists and current folder is not empty,
        # then create that folder
        if not os.path.exists(dest + '\\' + key) and template[key] != []:
            os.makedirs(dest + '\\' + key)
        for value in template[key]:
            # Raise error if file is not at the directory.
            if not os.path.exists(path + '\\' + key + '\\' + value):
                raise FileNotFoundError(f'File {value} is missing. Screenshots folder should contain scr00000.png (2K) and scr00001.png (4K).')
            shutil.copy(path + '\\' + key + '\\' + value, dest + '\\' + key + '\\' + value)
            # After copying to destination path delete old files from screenshots folder
            if key == 'screenshots':
                os.remove(path + '\\' + key + '\\' + value)

copy_files_to_directory(curr)
