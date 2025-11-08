import pathlib
import time
import re

rootPath = '\\\\TRUENAS\\data1'
unsorted = r'\\TRUENAS\data1\media\unsorted'


def dir_ok(dir_path: pathlib.Path, verbose: bool = False) -> bool:
    if verbose:
        print(f'path {dir_path} :')
        print(f'exists={dir_path.exists()}')
        print(f'is a directory={dir_path.is_dir()}')
    return dir_path.exists() & dir_path.is_dir()


def get_dir(dir_path: str) -> list[pathlib.Path]:
    p = pathlib.Path(dir_path)
    if not dir_ok(p, verbose=True):
        return []
    return list(p.iterdir())


def print_dir(dir_path: str) -> None:
    p = pathlib.Path(dir_path)
    if not dir_ok(p, verbose=True):
        return
    t = time.perf_counter()
    pl = list(p.iterdir())
    elapsed_time = time.perf_counter() - t
    print(f'list dir time = {elapsed_time}')

    # t = time.perf_counter()
    # file_count = sum(item.is_file() for item in pl)
    # dir_count = sum(item.is_dir() for item in pl)
    # elapsed_time = time.perf_counter() - t
    # print(f'dir count = {dir_count}  file count = {file_count} time = {elapsed_time}')

    file_count = 0
    dir_count = 0
    dirs = [False] * len(pl)
    files = [False] * len(pl)
    t = time.perf_counter()
    for idx, item in enumerate(pl):
        files[idx] = item.is_file()
        dirs[idx] = item.is_dir()
    elapsed_time = time.perf_counter() - t
    print(f'dir count = {dir_count}  file count = {file_count} time = {elapsed_time}')


def handle_dir(dir_path: pathlib.Path) -> None:
    print(f'path {dir_path} :')


def parse_name(name: str) -> None:
    g = re.search(r'..s\d{1,3}e\d{1,3}', name.lower())
    if not g:
        return
    # print(name[g.regs[0][0]+2: g.regs[0][1]])
    temp_l = g.group()[3:].split('e')
    season = int(temp_l[0])
    episode = int(temp_l[1])
    show_name = name[:g.regs[0][0]+2].replace('.', ' ')
    show_name = show_name.replace(' - ', ' ').strip()

    print(name)
    print(f'name: {show_name}, season {season}, episode {episode}')


def parse_names(file_list: list[pathlib.Path]) -> None:
    for i in range(100, 120):
        f = file_list[i].name
        parse_name(f)
        # print(f'name = {f}')


if __name__ == '__main__':
    # print_dir(unsorted)
    l = get_dir(unsorted)
    d = 'American.Gods.S02E05.WEBRip.x264-SHiTSPREAD[ettv]'
    # fd = pathlib.Path(unsorted).joinpath(d)
    # dir_ok(fd, True)
    # parse_name(d)
    parse_names(l)

