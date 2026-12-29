import sys
import re
import numpy as np
import matplotlib.pylab as plt
'''
Nevermind. I read up about it a bit more. This is just linear algebra, 
and I will implement it as such in numpy. 

This is just least squares. I should be better at recognizing these problems. 
This was good exercise. Unusual least squares. 
'''
def parse(lines):
	# first find all items that are words (not just at the beginning, but also in the line.
	items=set()
	for line in lines:
		result=re.findall(r"\b[A-Z]+\b", line)
		items.update(result)
	item_map={name: i for i,name in enumerate(sorted(items))}

	N=len(items) # number of columns of the big matrix. 

	## instructions is a list of matrix rows. Each row is an instruction in the equation form
	instructions=[]
	RHS=[]

	for line in lines:
		#check if it is an at line
		result=re.search(r"is at", line)
		if result:
			s=result.span()
			key=line[:s[0]].strip()
			values=[int(x) for x in line[s[1]:].strip().split(',')] 
			
			idx=item_map[key]
			row=np.zeros(N)
			row[idx]=1
			rhs_row=values
			instructions.append(row)
			RHS.append(rhs_row)

		#from - add to instructions
		result=re.search(r"from",line)
		if result:
			s=result.span()
			reference=line[s[1]:].strip()
			a=line[:s[0]].split(' ')
			key=a[0]
			values=[int(x) for x in a[2].split(',')]

			idx1=item_map[key]
			idx2=item_map[reference]
			
			row=np.zeros(N)
			row[idx1]=1
			row[idx2]=-1

			rhs_row=values
			instructions.append(row)
			RHS.append(rhs_row)

			
		#between
		result=re.search(r"between",line)
		if result:
			x=line.split(' ')
			key=x[0]
			# values=(x[3],x[5])
			idx0=item_map[key]
			idx1=item_map[x[3]]
			idx2=item_map[x[5]]

			row=np.zeros(N)

			row[idx0]=2
			row[idx1]=-1
			row[idx2]=-1

			rhs_row=[0,0]
			instructions.append(row)
			RHS.append(rhs_row)

	instructions=np.asarray(instructions)
	RHS=np.asarray(RHS)



	return instructions, RHS, item_map


if __name__=="__main__":
	fname=sys.argv[1]

	lines=[]
	with open(fname) as f:
		for line in f:
			lines.append(line.strip())

	# print(lines)
	instructions, rhs, item_map = parse(lines)
	print(np.shape(instructions))
	print(np.shape(rhs))
	x,res,rank,s=np.linalg.lstsq(instructions,rhs)

	idx=item_map['X']
	print(f'idx={idx}')
	# print(f'x={x}')
	# print(f'res={res}')
	# print(f'rank={rank}')
	# print(f'sing vals={s}')

	print(f'solution is {x[idx]}')


	# print(x[idx])
	


	# printat()