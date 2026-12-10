'''
here is the outline of the solution. it is simple and probably fine for the first puzzle. 
the grid is 141x141 so it's not too big, and doable with this simple brute force ish solution.

for reach row i:
	for each tree, find all subsequent trees (on the right of it)
	so for each pair we found on row i:
		the pair defines a square: to check if it is valid, check if the necessary trees exist (O(1))
		 	if yes, count it. 
	go to the next row down.

so in essence the idea is to check every possibility by going left right, top to down. It is O(N^2) to find all the pairs in a row, 
and O(1) to check whether the square is valid. Since we are going left to right, top to down, sequentially then we are going to not overcount. 
BUT THERE WILL BE EDGE CASES LIKE CRAZY. actually I am overreacting, there will be edge cases to handle, but it shouldn't be super hard.

However, I have a sense that there may be a mathematical solution here. I shouldn't look it up on reddit. 

#.#.#
.....
#.#.#
.....
#.#.#

This example makes me think that the brute-force ish solution is what they want. Ok, I will try to implement it.
'''
import sys



if __name__=="__main__":
	fname=sys.argv[1]

	forest=[]
	with open(fname) as f:
		for line in f:
			forest.append([x=="#" for x in list(line.strip())])

	N=len(forest[0])
	M=len(forest)
	print(N)
	print(M)


	#sparse forest, so that we don't go N^2 twice. 
	#this is a list with M rows and each row contains only the positions of the trees in that row.
	#so it's each row `compressed' across columns. 
	sparse_forest=[]
	for row in range(M):
		curr_row=[]
		for col in range(N):
			if forest[row][col]:
				curr_row.append(col)
		sparse_forest.append(curr_row)
	# print(sparse_forest)
	# print(forest)

	#now let's count squares
	count=0
	for row in range(M):
		curr_row=sparse_forest[row]
		for i in range(len(curr_row)):
			left=curr_row[i]
			for j in range(i+1, len(curr_row)):
				right=curr_row[j]
				side_length=right-left
				# print(f'side: row={row}, left={left}, right={right}')
				bottom_row=row+side_length
				# print(f'bottom row={bottom_row}')
				if bottom_row>=M:
					continue
				
				if forest[bottom_row][left] and forest[bottom_row][right]:
					# print(f'square accepted at row: {bottom_row}')
					count+=1


	print(count)
