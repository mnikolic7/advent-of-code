import sys
import math

#I will count everything in the way the problem statement counts: starting from 1. 
#I will adjust indices accordingly...

def generate_sequence(n,L=68):
	seed=list(range(n))
	# seed=['a','b','c','d','e'] #just to check with the problem statement.

	i=1
	while len(seed)<=L: 
		appendage=seed[i-1:i+i-1]
		seed.extend(appendage[::-1])
		i+=1

	return seed

#for a position k, find which block it belongs to. 
def get_block(k,seed_len=8):
	k=k-seed_len
	# m is the smallest number such that m*(m+1)/2 is greater than or equal to k
	m=math.ceil(math.sqrt(2*k+0.25) - 0.5)
	return m

#for a letter at position k, return the position of where it was copied
def get_position(k,seed_len=8):
	m=get_block(k)
	# k is within mth block. 
	d=m*(m+1)//2 - k
	return m+d+seed_len

#recursion. I could also write this with a while loop, which I did originally
#but I decided to exercise. 
def get_original_position(k,seed_len=8):
	if k<seed_len:
		return k
	k=get_position(k,seed_len=seed_len)
	return get_original_position(k,seed_len=seed_len)

def get_word_pass(start,end,seed):
	seed_len=len(seed)
	wordpass=''
	for i in range(start,end):
		# print(f'looking at position {i}. start:{start}, end:{end}')
		position=get_original_position(i,seed_len=seed_len)
		# print(f'original_position is at {position}, index should be {position-1}')
		wordpass+=seed[position-1] #beacuse of counting. I hate counting. 

	return wordpass


if __name__=="__main__":
	fname=sys.argv[1]

	with open(fname) as f:
		seed=f.readline().strip().split(' ')[1]
		start=int(f.readline().strip().split(' ')[2])
		length=int(f.readline().strip().split(' ')[2])

	## part 1:

	# sequence=generate_sequence(len(seed),L=start+length)
	# # print(sequence)

	# idx=sequence[start-1:start+length-1] #because the problem counts starting from 1 and python from 0
	# result=''
	# for i in idx:
	# 	result+=seed[i]

	# print(f'Password word that you should pass is: {result}. [Part 1]')

	## part 2
	# # dceacbed # #

	# for i in range(6,20):
		# print(f'position: {get_final_position(i)}')
	wordpass=get_word_pass(start,start+length, seed)
	print(f'Password word that you should pass is: {wordpass}. [Part 2]')
	# print(f'Password word that you should use  is: dceacbed. [Part 1]')

	
	#debugging
	# for i in range(1,10):
		# print(i*(i+1)//2) # this is the block id. 

	# for i in range(6,20):
		# print(f'{i} --> {get_position(i)}')


	# cpfvvbcgqfbcpfqd was the wrong answer.
	# cpfvvbcgqfbcpfqd
	# 100000000000000
	# 100000000000060

