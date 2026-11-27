import os
import shutil

start_path = '/home/mtlinux/Games/Space Engine/0973_Patch/'
dest_path = '/home/mtlinux/Games/Space Engine/0973_Patch/places/'

check = ''
while '/' not in check:
    check = input('Enter folder name with /: ')
dest_path += check

for curr_path, folders, files in os.walk('.'):
    # 'screenshots' == curr_path[2:2 + len('screenshots') + 1]

    if 'config' in curr_path or 'export' in curr_path or 'screenshots' in curr_path:
        os.makedirs(dest_path + curr_path[2:] + '/')
        start_path_tmp = start_path + curr_path[2:] + '/'
        dest_path_tmp = dest_path + curr_path[2:] + '/'
        if 'scr00002.png' not in files:
            for curr_file in files:
                # if curr_file[:3] not in ('pla', 'scr', 'RS ', 'RSC'):
                #     raise FileNotFoundError(f"File {curr_file} not found.")
                if curr_file == 'places.cfg':
                    places = open(start_path_tmp + curr_file, 'r', encoding = 'cp1251')
                    if places.read().count('Place') > 1:
                        raise ValueError('Only one location should be saved.')
                shutil.copy(start_path_tmp + curr_file, dest_path_tmp + curr_file)
                if curr_file not in ('main.cfg', 'spacecrafts.cfg', 'universe.cfg', 'user.cfg'):
                    os.remove(start_path_tmp + curr_file)
                print(start_path_tmp + curr_file, '----->', dest_path_tmp + curr_file)
        else:
            raise FileExistsError('scr00000.png should be 1920x1080, scr00001.png - 3840x2160 - copy to another directory and delete original one, no scr00002+.png allowed.')
    for curr_folder in folders:
        if 'config' in curr_folder or 'export' == curr_folder or 'screenshots' == curr_folder:
            print(curr_path, curr_folder, files)
