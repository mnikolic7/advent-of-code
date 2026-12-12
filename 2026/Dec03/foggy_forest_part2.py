'''
I looked around on reddit a bit, wihtout spoiling things by looking at the day 3 part 1 tags.
It looks like most people solved this the same way as I did. 

For the second part, I think I should do the same thing, but I will have to check all pairs of trees. 
A neat trick I learned from reddit comments is that python supports complex numbers and I should use it. 
It will make the complicated checks a bit easier. 

#I have to admit, this was easier than I thought. All you need is to think abit, and it works so well. First try.
'''


#counterclockwise
def rot90(d):
	return -d.imag+1j*d.real

def isTree(pos, forest):
	a=int(pos.real)
	b=int(pos.imag)
	

	N=len(forest[0])
	M=len(forest)
	if a<0 or a>=M or b<0 or b>=N:
		return False
	else:
		return forest[a][b]

import sys


if __name__=="__main__":
	fname=sys.argv[1]

	forest=[]
	with open(fname) as f:
		for line in f:
			forest.append([x=="#" for x in list(line.strip())])

	N=len(forest[0])
	M=len(forest)
	# print(N)
	# print(M)


	list_of_trees=[]
	for row in range(M):
		for col in range(N):
			if forest[row][col]:
				list_of_trees.append(row+1j*col)
	print(list_of_trees)

	#now let's count squares, by looking at the pairs of points.
	T=len(list_of_trees)
	count=0
	for i in range(T):
		for k in range(i+1,T):
			z0=list_of_trees[i]
			z1=list_of_trees[k]

			d=z1-z0
			d90=rot90(d)
			d180=rot90(d90)
			d270=rot90(d180)

			if isTree(z1+d90,forest) and isTree(z1+d90+d180,forest):
				count+=1




	print(count//2)
