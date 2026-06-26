import time
import os
def readstat():
	matrix = []
	with open("/proc/stat") as f:
		for i in range(9):
			row = list(map(int,f.readline().split()[1:]))
			matrix.append(row)
	return matrix

def get_cpu_usage():
	r1=readstat()

	time.sleep(1)

	r2=readstat()

	delta =[]

	for a,b in zip(r1,r2):
		row = []
		for c,d in zip(a,b):
			row.append(d-c)
		delta.append(row)



	total = []
	idle = []
	busy = []
	usage = []
	for row in delta:
		t=sum(row)
		i=row[3]+row[4]
		total.append(t)
		idle.append(i)
		busy.append(t-i)
		if t==0:
			usage.append(0)
		else:

			usage.append(((t-i)/t)*100)
	return usage

def main():
	while True:
		usage = get_cpu_usage()
		os.system("clear")

		print(f"Overall CPU Usage = {usage[0]:.1f}%\n")
		for i in range(8):
			print(f'CPU{i} usage = {usage[i+1]:.1f}%\n')


		overall = usage[0]
		avg = sum(usage[1:]) / len(usage[1:])

		print(f"Overall: {overall:.2f}%")
		print(f"Average: {avg:.2f}%")
if __name__ == "__main__":
	main()
