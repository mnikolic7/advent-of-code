import sys
import re
import matplotlib.pylab as plt

# part 2 is qualitatively different.
# what I did in part 2 is: I made a pass through all rel, and then all betweens
# this creates a loop that X is in. 
# let me first do some testing to find out where the remaining items come from.
# if they are all from between, there is no solution, but I can maybe figure out what
# kind of loop it is. 

# in my input there are: 609 items, but 811 instructions.
# so that's interesting. ugh! for one, I need to check them all, and my dictionary implementation 
# has overwritten some. So I should use a list for the LIST of instructions. ugh! 


# the other idea I had was to stochastically go throguh remaining items and let it loop.
# this would potentially get lucky and get the right answer. This would be a real ML solution.
# This may not be necessary, assuming there is a solution. I can just go twice through the list.


'''next day:
# I realized that this is too complicated. I looked at
https://www.reddit.com/r/adventofcode/comments/1yez2i0/2026_day_7_part_2_why_your_solution_for_part_2/
[but only the post not the comments]
that explains the full difficulty. 

1) So first I need to re-implement this as a set of equations. That will work better and automatically
it will let me analyze the converse statements. 

2) this can be achieved by using the complex number support in python. So I need to rewrite this.
I have to think about it for a second, and search for what tools exist already to solve linear algebra.

'''
def parse(lines):
	## parse
	instructions=[]

	for line in lines:
		#check if it is an at line
		result=re.search(r"is at", line)
		if result:
			s=result.span()
			key=line[:s[0]].strip()
			values=tuple([int(x) for x in line[s[1]:].strip().split(',')]) #so pythonic.
			T='at'
			instructions.append([T, key, values])

		#from - add to instructions
		result=re.search(r"from",line)
		if result:
			s=result.span()
			reference=line[s[1]:].strip()
			a=line[:s[0]].split(' ')
			key=a[0]
			values=tuple([int(x) for x in a[2].split(',')])
			T='from'
			instructions.append([T,key, values, reference])

		#between
		result=re.search(r"between",line)
		if result:
			x=line.split(' ')
			key=x[0]
			values=(x[3],x[5])
			# between[key]=values
			T='between'
			instructions.append([T,key,x[3],x[5]]) # do this gnarly bad coding for quick solution

	return instructions

def printat():
	global at
	print('-'*20 + ' at ' + '-'*20)
	for key, val in at.items():
		print(f'{key} at {val}')

def update():
	global at
	global instructions
	global remaining
	
	for i in instructions:

		if i[0]=='between'


		valid=set(at)
		if (val[0] in valid) and (val[1] in valid):
			x1,y1=at[val[0]]
			x2,y2=at[val[1]]

			at[key]=((x1+x2)//2, (y1+y2)//2)
			remaining.discard(key)
			# print('-'*40)
			# print(f'added bet: {key}')
			# printat()
			px,py=at[key]
			ax.plot(px,py,'gs')


if __name__=="__main__":
	fname=sys.argv[1]

	lines=[]
	with open(fname) as f:
		for line in f:
			lines.append(line.strip())

	# print(lines)
	instructions = parse(lines)
	names=set()
	at={}

	for i in instructions:
		T=i[0]
		names.add(i[1])
		if T=="at":
			key=i[1]
			vals=i[2]
			at[key]=vals
			instructions.remove[i]	

	print(f'total items = {len(names)}')
	print(f'there are currenty {len(at)} known positions.')
	remaining = names - set(at)
	print(f'there are currently {len(remaining)} unknown positions.')

	## ok now, let's update what we can. 
	fig,ax=plt.subplots(1,1, figsize=(8,6))
	for key, val in at.items():
		ax.plot(val[0],val[1],'k.')

	count=0
	update()

	plt.show()
	
	print(f'total items = {len(names)}')
	print(f'there are currenty {len(at)} known positions.')
	remaining = names - set(at)
	print(f'there are currently {len(remaining)} unknown positions.')


	# printat()