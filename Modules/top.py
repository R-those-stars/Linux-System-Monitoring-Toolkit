from Modules.readstat import get_cpu_usage
from Modules.memory import get_memory_usage
from Modules.process_stat import get_top_processes
import os
import time

def main():
	while True:
		os.system("clear")
		cpu = get_cpu_usage()
		mem = get_memory_usage()
		procs = get_top_processes()

    # render dashboard
	
		print(f'''==================================================
             Linux System Toolkit
==================================================

CPU
--------------------------------------------------
Overall CPU Usage : {cpu[0]}%''')

		for i in range(len(cpu)):
			print(f"CPU{i} : {cpu[i]}%")
		print(f'''\nMEMORY
--------------------------------------------------
Total : {mem['Total']} MB
Free  : {mem['Free']} MB
Used  : {mem['used']} MB
Usage : {mem['percent']} %''')
		print('''\nTOP PROCESSES
--------------------------------------------------
PID      MEM(KB)      NAME''')
		for i in procs:
			print(f"{i[0]}\t{i[2]}\t{i[1]}")
		time.sleep(2)
if __name__=="__main__":
	main()
