import sys
import re
import matplotlib.pylab as plt

# I made quite a brute force solultion.
# head through the wall. This might work since the input is not huge.
# after solving it, I realize this is exactly what was intended. 
# because it doesn't work for part 2 meaning that shovel is doable. 
#part 2 is qualitatively different.

def parse(lines):
	## parse
	at={}
	rel={}
	between={}
	remaining=set(rel) | set(between)

	for line in lines:
		#check if it is an at line
		result=re.search(r"is at", line)
		if result:
			s=result.span()
			key=line[:s[0]].strip()
			values=tuple([int(x) for x in line[s[1]:].strip().split(',')]) #so pythonic.
			# print(f'key={key}, val={values}')
			at[key]=values

		#from
		result=re.search(r"from",line)
		if result:
			s=result.span()
			reference=line[s[1]:].strip()
			a=line[:s[0]].split(' ')
			key=a[0]
			values=tuple([int(x) for x in a[2].split(',')])
			rel[key]=[reference, values]

		#between
		result=re.search(r"between",line)
		if result:
			x=line.split(' ')
			key=x[0]
			values=(x[3],x[5])
			between[key]=values
	return at, rel, between

def printat():
	global at
	print('-'*20 + ' at ' + '-'*20)
	for key, val in at.items():
		print(f'{key} at {val}')

def update_between():
	global at
	global between
	global remaining
	# between:
	for key, val in between.items():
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

def update_rel():
	global at
	global rel
	global remaining
	# rel
	for key, val in rel.items():
		reference=val[0]
		if reference in set(at):
			dx,dy=val[1]
			xr,yr=at[reference]

			at[key]=(xr+dx,yr+dy)
			remaining.discard(key)
			# print('-'*40)
			# print(f'added rel: {key}')
			# printat()
			px,py=at[key]
			ax.plot(px,py,'r*')



if __name__=="__main__":
	fname=sys.argv[1]

	lines=[]
	with open(fname) as f:
		for line in f:
			lines.append(line.strip())

	# print(lines)
	at, rel, between = parse(lines)
	remaining=set(rel) | set(between)

	## ok now, let's update what we can. 
	fig,ax=plt.subplots(1,1, figsize=(8,6))
	for key, val in at.items():
		ax.plot(val[0],val[1],'k.')

	count=0
	#just be a brute and it will work. 
	while 'SHOVEL' in remaining:
		update_rel()
		update_between()
		print(f'went {count} times through the loop')
		count+=1

	plt.show()
	print(f'found {len(at)} out of {len(lines)}')
	print(f'remaining {remaining}')
	print(f'len remaining {len(remaining)} out of {len(lines)}')
	print(f'SHOVEL = {at['SHOVEL']}')

	# printat()