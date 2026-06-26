from Modules import memory
from Modules import readstat
from Modules import disk
from Modules import pid
from Modules import top
from Modules import disk_written
from Modules import process_stat
import argparse
parser = argparse.ArgumentParser(
    description="Linux System Monitoring Toolkit"
)

parser.add_argument(
    "module",
    help="Module to execute"
)

args = parser.parse_args()
if args.module == "memory":
    memory.main()

elif args.module == "disk":
    disk.main()

elif args.module == "write":
    disk_written.main()

elif args.module == "process":
    process_stat.main()

elif args.module == "tree":
    pid.main()

elif args.module == "read":
    readstat.main()

elif args.module == "top":
    top.main()

else:
    print("Unknown module.")
    print("Available modules:")
    print("memory")
    print("disk")
    print("write")
    print("process")
    print("tree")
    print("read")
    print("top")
