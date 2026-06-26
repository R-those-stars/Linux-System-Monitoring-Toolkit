def get_disk_stat():
	import time

	def written_sectors():
		with open("/proc/diskstats") as f:
			data = f.readlines()
			for line in data:
				if line.split()[2] == "sda":
					return int(line.split()[9])
	ws1 = written_sectors()
	time.sleep(2)
	ws2 = written_sectors()
	delta = ws2 - ws1
	delta_bytes = delta*512
	delta_Kb = delta_bytes/1024
	delta_Mb = delta_Kb/1024
	return delta_Mb
#	print("Written: ",delta_Mb,"MB")
def main():
	print("Written: ",get_disk_stat(),"MB")
if __name__=="__main__":
	main()

