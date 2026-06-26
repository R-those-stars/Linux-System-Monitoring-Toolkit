import os
def get_top_processes(n=10):
	processes = []
	for pid in os.listdir("/proc"):
		if pid.isdigit():
			with open(f"/proc/{pid}/status") as f:
				data = f.readlines()
				memory = None
				for line in data:
					sl=line.split()
					if sl[0]=="Name:":
						name = sl[1]
					if sl[0]=="Pid:":
						pid = sl[1]
					if sl[0]=="VmRSS:":
						memory=int(sl[1])
				if memory:
					process=(pid,name,memory)
					processes.append(process)

	processes.sort(key=lambda x: x[2], reverse=True)
	return processes[:n]

def main():
	print(f"{'PID':<8}{'NAME':<25}{'MEMORY(KB)':>12}")
	#print("PID\tNAME\t\tMEMORY(kb)")
	for i in get_top_processes(15):
		#print(f"{i[0]}\t{i[1]}\t\t{i[2]}")
		print(f"{i[0]:<8}{i[1]:<25}{i[2]:>12}")

if __name__=="__main__":
	main()
