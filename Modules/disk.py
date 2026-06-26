def get_disk_storage():
	import os

	stats=os.statvfs("/")

	total = stats[0]*stats[2]
	free=stats[0]*stats[3]
	used = total -free
	used = used*0.000000001
	total = total*0.000000001
	free = free*0.000000001
	return [total,free,used]


def main():
	list = get_disk_storage()
	total = list[0]
	free = list[1]
	used = list[2]


	str=f'''
===== DISK MONITOR =====

Total Space : {total:.2f} GB
Used Space  : {used:.2f} GB
Free Space  : {free:.2f} GB

Usage       : {(used/total)*100} %
'''

	print(str)
if __name__=="__main__":
	main()
