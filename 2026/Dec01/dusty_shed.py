import sys

def merge_sort(items):
	#base
	N=len(items)
	if N <= 1:
		return items.copy()

	#split
	middle=N//2
	left=items[:middle]
	right=items[middle:]

	left=merge_sort(left)
	right=merge_sort(right)

	#merge
	i=0
	j=0
	merged=[]
	while (i<len(left)) and (j<len(right)):
		if left[i]<=right[j]:
			merged.append(left[i])
			i+=1
		else:
			merged.append(right[j])
			j+=1

	if i<len(left):
		merged.extend(left[i:])
	if j<len(right):
		merged.extend(right[j:])

	return merged

#return indices of the three largest numbers in the list
def argmax3(nums):
	idx=[]
	best_vals=[]

	for i,n in enumerate(nums):
		j=0
		while j<len(best_vals) and n<best_vals[j]:
			j+=1

		if j<3:
			best_vals.insert(j,n)
			idx.insert(j,i)

			if len(best_vals)>3:
				best_vals.pop()
				idx.pop()

	return idx

def three_most_common(items):
	#I will sort, then count along the list. This makes it easy to think about it and it's my lazy thinking while I am in a boring meeting.

	# items.sort() # This is the way to go, but for a bit of fun and exercise, I implemented my own merge sort above.
	items=merge_sort(items)

	#count occurences and save which item and how many times
	curr_count=0
	curr_item=-1
	
	occurences=[]
	reference_items=[]

	for i in range(0, len(items)):
		#compare with previous, if different, save and reset.
		#if different
		if items[i]!=curr_item:
			#Count them
			occurences.append(curr_count)
			reference_items.append(curr_item)
			#reset
			curr_item=items[i]
			curr_count=0
		else: #continue counting
			curr_count+=1
	occurences=occurences[1:]
	reference_items=reference_items[1:]

	# print('occurences')
	# print(occurences)
	# print('items')
	# print(reference_items)


	idx_list=argmax3(occurences)
	# print('top 3 indices')
	# print(idx_list)
	# for i in idx_list:
	# 	print(f'occurence {occurences[i]}')
	# 	print(f'of item {reference_items[i]}')


	prod=1
	for i in idx_list:
		prod*=reference_items[i]

	return prod


if __name__=="__main__":
	fname=sys.argv[1]

	items=[]
	with open(fname) as f:
		for line in f:
			items.append(int( line.strip()) )

	prod=three_most_common(items)
	print(prod)