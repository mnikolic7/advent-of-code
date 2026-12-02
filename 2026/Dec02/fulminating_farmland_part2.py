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


def count_occurences(items):
	items.sort() # This is the way to go, but for a bit of fun and exercise, I implemented my own merge sort above.
	curr_count=0
	curr_item=-1
	
	occurences=[]
	reference_items=[]

	for i in range(len(items)):
		#compare with previous, if different, save and reset.
		#if different
		if items[i]!=curr_item:
			#Count them
			occurences.append(curr_count)
			reference_items.append(curr_item)
			#reset
			curr_item=items[i]
			curr_count=1
		else: #continue counting
			curr_count+=1
	#oops I forgot this in the first version, but it didn't matter. But I found it now. 
	occurences.append(curr_count)
	reference_items.append(curr_item)

	occurences=occurences[1:]
	reference_items=reference_items[1:]

	return dict(zip(reference_items,occurences))


if __name__=="__main__":
	fname=sys.argv[1]

	with open(fname) as f:
		waypoints=list(f.readline().strip())

	waypoints=roy2int(waypoints)

	#this may be easier than I thought. 

	#I will use the Dec 1 code I wrote to count the occurrences. Why not? 
	#Python's Counter is better, but I am trying to stay away from packages for exercise.
	#slightly modified above.

	wp_dict=count_occurences(waypoints)

	if 0 in wp_dict:
		wp_dict[6]=wp_dict.pop(0) #rename 0 to 6

	prev_state=0
	total_distance=0
	while wp_dict:
		available_states=list(wp_dict.keys())
		
		print(f'av states: {available_states}')
		print(f'dictionary: {wp_dict}')

		curr_state=max(available_states)
		print(f'curr state: {curr_state}')
		
		initial_step=(curr_state-prev_state)%6
		if initial_step==0:
			initial_step=6

		total_distance+= 6*(wp_dict.pop(curr_state)-1)+initial_step
		print(f'total_distance {total_distance}')
		
		prev_state=curr_state
	

	print(total_distance)




