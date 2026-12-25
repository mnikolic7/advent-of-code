
# input. I am simply going to hardwire it into functions.
# [bksp]
# [4]
# [9]
# [oct]
# [0->2]
# [1->9]
# [/2]
# [*8]
# [*5] 

import sys

#val is a string, in and out
def bksp(val):
	if len(val)==1:
		return "0"
	else:
		return val[:-1]

def press4(val: str) -> str:
	if val=="0":
		result="4"
	elif len(val)>=4:
		result=val
	else:
		result=val+"4"
	return result

def press9(val):
	if val=="0":
		result="9"
	elif len(val)==4:
		result=val
	else:
		result=val+"9"
	return result

def pressOct(val):
	temp_val=val
	val=int(val)
	sign=""
	if val<0:
		sign="-"
		val=-1*val

	result=""

	while val>0:
		result=str(val&7)+result
		val=val>>3
	if len(result)>4:
		return temp_val
	else:
		return sign+(result or "0")

def press0to2(val):
	# print(f'str={val}')
	val=val.replace("0", "2") #strings are immutable...
	# print(f'0to2 replaced={val}')
	return val


def press1to9(val):
	# print(f'str={val}')
	val=val.replace("1", "9") #strings are immutable...
	# print(f'1to9 replaced={val}')
	return val

def div2(val):
	return str(int(val)//2)

def mult5(val):
	result= str(int(val)*5)
	if len(result)>4:
		return val
	else:
		return result

def mult8(val):
	result= str(int(val)*8)
	if len(result)>4:
		return val
	else:
		return result


def mult9(val):
	result= str(int(val)*9)
	if len(result)>4:
		return val
	else:
		return result


def press_buttons():
	numbers=set()

	funcs=[bksp, press4, press9, pressOct, press0to2, press1to9, div2, mult5, mult8]
	# funcs=[press9, mult9, div2, press1to9, pressOct, bksp] #test

	def find_next(val, depth=0):
		if val in numbers:
			return
		if len(val)>4:
			return

		print(f'val={val}, depth={depth}')
		numbers.add(val)

		for button in funcs:
			if button == bksp and val=="0":
				continue
			find_next(button(val),depth+1)


	find_next('0')
	return numbers




if __name__=="__main__":
	sys.setrecursionlimit(15000) #wow. I needed to do this. fun.
	numbers=press_buttons()

	total=0
	for i in numbers:
		total+=int(i)
	print(f'sum={total}')
