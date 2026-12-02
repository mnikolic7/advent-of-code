import sys
import pandas as pd
#fast practical solution
#mainly a copy of a reddit comment: 
# https://www.reddit.com/r/adventofcode/s/ZnXAsSm2YS 

#I should consider doing solutons in pandas, since I could use more pandas practice. 

if __name__=="__main__":
	fname=sys.argv[1]
	df=pd.read_csv(fname,header=None)
	df=df.value_counts()
	df=df.reset_index()
	print(df[0].head(3).prod())
	print(df[0].tail(3).prod())
