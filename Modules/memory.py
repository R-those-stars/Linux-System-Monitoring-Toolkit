def get_memory_usage(switch=1):

	f= open("/proc/meminfo")

	data = f.readlines()

	dict = {}

	for line in data:
		parts = line.split()
		key=parts[0].rstrip(":")
		dict[key]=int(parts[1])
	used = dict['MemTotal']-dict['MemAvailable']
	p_used = (used/dict['MemTotal'])*100
	if switch == 2:
		return dict
	return {'Total':dict['MemTotal']/1024,'Free':dict['MemFree']/1024,'used':used/1024,'percent':p_used}

def main():

	dict = get_memory_usage(2)
	used = dict['MemTotal']-dict['MemAvailable']
	p_used = (used/dict['MemTotal'])*100



	output = f'''
------Memory Tracher-------

Total RAM : {round(dict['MemTotal']/1024,2)} MB
Free RAM  : {round(dict['MemFree']/1024,2)} MB
Used RAM  : {round(used/1024,2)} MB
Available : {round(dict['MemAvailable']/1024,2)} MB

Cached    : {round(dict['Cached']/1024,2)} MB
Buffers   : {round(dict['Buffers']/1024,2)} MB

RAM Usage : {p_used:.2f}%
--------------------------'''


	print(output)
if __name__=="__main__":
	main()
