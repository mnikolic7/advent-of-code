import sys

#convert waypoints to integers
def roy2int(waypoints):
	int_waypoints=[]
	for char in waypoints:
		if char == 'r':
			i=0
		elif char == 'o':
			i=1
		elif char == 'y':
			i=2
		elif char == 'g':
			i=3
		elif char == 'b':
			i=4
		elif char == 'v':
			i=5
		int_waypoints.append(i)

	return int_waypoints


if __name__=="__main__":
	fname=sys.argv[1]

	with open(fname) as f:
		waypoints=list(f.readline().strip())

	waypoints=roy2int(waypoints)

	total_distance=0
	prev_state=0
	for waypoint in waypoints:
		curr_distance=(waypoint-prev_state)%6
		prev_state=waypoint
		# print(f'initial difference: {curr_distance}')
		if curr_distance==0:
			curr_distance=6
		# print(f'current distance: {curr_distance}')
		total_distance+=curr_distance

	print(f'Total distance: {total_distance}')
