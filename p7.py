import os
from datetime import datetime

def get_files(directory):
    return [f for f in os.listdir(directory) if os.path.isfile(os.path.join(directory, f))]

def main():
    for f in get_files("/Volumes/cache"):
        st = os.stat("/Volumes/cache/" + f)
        # print(st)
        dt = datetime.fromtimestamp(os.stat("/Volumes/cache/"+f).st_mtime)
        print(f"{f[:30]:30}  : {dt}")

if __name__ == "__main__":
    main()
