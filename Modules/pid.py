def build_process_tree():
	import os
	seed={}
	for pid in os.listdir("/proc"):
		if pid.isdigit():
			with open(f"/proc/{int(pid)}/stat") as f:
				data = f.readline().split()
				seed[data[0]] = {"name":data[1],"state":data[2],"ppid":data[3]}
	children={}
	for i in seed:
		childlist = []
		for k in seed:
			if seed[k]["ppid"]==i:
				childlist.append(k)
		children[i]=childlist
	return [seed, children]

def pstree(pid,seed,children,depth=0):
	if pid == '1' or pid == '2':
		print(pid, seed[pid]["name"])
	else:
		print("	"*depth," ├─",pid, seed[pid]["name"])

	for child in children[pid]:
		pstree(child,seed,children,depth + 1)

def main():
	print('''==================================================
             Process Tree
==================================================''')
	list = build_process_tree()

	pstree("1",list[0],list[1],0)
	pstree("2",list[0],list[1],0)
if __name__=="__main__":
	main()
