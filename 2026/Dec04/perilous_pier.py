'''
my input has codes of length at most 8. 

Strategy: i solved it with pen and paper. it is a matching problem. 

ok, so here it is on the example of the test inputs:
----
1) rgbrgbrgbr

try: instruction of length 1:
	1234567890 ["0" is a placeholder for 10 here...]
	1111111111 [i mod 1]
	rgbrgbrgbr
	
	is everything at position i mod 1 the same? no. try length 2:
	1234567890
	1212121212 [i mod 2]
	rgbrgbrgbr
	
	letters at position i mod2=0, are they all the same? 
	letters at position i mod2=1, are they all the same? 
	
	no. try next length.
	
	1234567890
	1231231231 [i mod 3]
	rgbrgbrgbr
	
	are letters at all values of i mod 3 matching? YES. So we need code of length 3. 

	You can find out what that code is by matching the positions. but we don't care. 
	we just care about the length. :)

same for the rest:

?rv
o??v???y
??bg?v??
??b?????
???
'''

import sys

def compare(char_a, char_b):
	if char_a=="?" or char_b=="?":
		return True
	else:
		return char_a==char_b

def find_first_nonwildcard(sublist):
	for item in sublist:
		if item!="?":
			return item

	return "?"

def how_many_instructions(barcode):
	barcode=list(barcode)
	N=len(barcode)

	solved=False
	m=1

	while not solved:
		# print(f'm={m}')
		all_match=True 

		for start in range(m):
			sublist=[barcode[i] for i in range(start,N,m)]
			# print(f'sublist={sublist}')

			reference=find_first_nonwildcard(sublist) #this was one bug I had to be careful about, since I made a comparison that was not transitive!
			curr_match=all(compare(x,reference) for x in sublist)
			# print(f'they all match == {curr_match}')
			if not curr_match:
				all_match=False
				break
		
		if all_match:
			solved=True
		else:
			m+=1

	return m

def part1(fname):
	lines=[]
	with open(fname) as f:
		for line in f:
			lines.append(line.strip())

	# check the lenght of the longest barcode
	L=[len(line) for line in lines]
	max_len=max(L)
	# print(max_len) 
	# it is 8 in my input... this means that a simple brute-force-ish approach will work. 
	# these are CS puzzles after all. :)

	# x=how_many_instructions(lines[2])
	# print(x)

	sum=0
	for line in lines:
		instr=how_many_instructions(line)
		print(instr)
		sum+=instr

	print(f'final sum = {sum}')

def part2(fname):
	giant_barcode=''
	with open(fname) as f:
		for line in f:
			giant_barcode+=line.strip()

	# check the lenght of the longest barcode
	print(len(giant_barcode))
	print(giant_barcode)

	instr=how_many_instructions(giant_barcode)
	print(f'final_sum = {instr}')


if __name__=="__main__":
	fname=sys.argv[1]

	# print('---part 1---')
	# part1(fname)
	print('---part 2---')
	part2(fname)


