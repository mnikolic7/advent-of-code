import sys

def generate_sequence(n,L=68):
	seed=list(range(n))
	# seed=['a','b','c','d','e'] #just to check with the problem statement.

	i=1
	while len(seed)<=L: 
		appendage=seed[i-1:i+i-1]
		seed.extend(appendage[::-1])
		i+=1

	return seed


if __name__=="__main__":
	fname=sys.argv[1]

	with open(fname) as f:
		seed=f.readline().strip().split(' ')[1]
		start=int(f.readline().strip().split(' ')[2])
		length=int(f.readline().strip().split(' ')[2])

	sequence=generate_sequence(len(seed),L=start+length)
	# print(sequence)

	idx=sequence[start-1:start+length-1] #because the problem counts starting from 1 and python from 0
	result=''
	for i in idx:
		result+=seed[i]

	print(f'Password word that you should pass is: {result}')