import sys
import numpy as np
import matplotlib.pylab as plt
import math

#assume that if you are inside the grid, you are connected to all your neighbors.
#also assume there exists a central node i.e. lengths of the grid sides are odd.
#ok, for part 2 we should just do what I wanted to do for part 1 anyway. Plot the grid.
#then it will be easy. Plus the part 2 gives the necessary positioning to orient the grid.
#to untangle, start from the center and build outwards. Then rotate and and flip the
#the whole grid as necessary. 


#this has been fun to learn how to use the dictionaries in python.

def remove_node(node,connections):
	for neighbor in list(connections[node]):
		connections[neighbor].remove(node)
	connections.pop(node,None)

	return connections

def find_center(connections):
	while len(connections)>1:
		node_list=list(connections)
		edge_nodes=find_edge_nodes(connections)
		for edge_node in edge_nodes:
			remove_node(edge_node,connections)
	return connections

#return binary list.
def find_edge_nodes(connections):
	edge=[len(x)<4 for x in connections.values()]
	node_list=list(connections)
	edge_nodes=[node_list[i] for i in range(len(node_list)) if edge[i]]
	return edge_nodes

#reconstruct the grid
def untangle(connections):
	'''
	plan: 
	1. pick a corner
	2. follow its connection until you reach another corner.
		you have now reconstructed one side.
	3. each node now has one neighbor that has not been assigned.
		assign them coordinates and connect them 
	4. repeat 3 for those neighbors. 
	5. stop when you find that all neighbors are assigned (last row)
	6. plot the grid. 
	'''
	##first deep copy for safety. Treat conn as read-only. 
	## always use as a reference for edges. Everything else can be a set. 
	# s_... means it's a set
	# d_... means it's a dictionary.
	d_conn={node: edges.copy() for node, edges in connections.items()}

	##assume square grid. 
	N=int(math.sqrt(len(d_conn)))
	grid=np.full((N,N),0)
	# I will use a 2D array - I like those from my experience instead of a list of points with coordiantes

	#all_edge_nodes including corners
	s_edge_nodes={node for node, edges in d_conn.items() if len(edges)<4}
	# print(f'all edge nodes: {edge_nodes}')
	s_visited=set()

	##pick any corner.
	s_remaining_corners={node for node, edges in d_conn.items() if len(edges)==2}
	root = s_remaining_corners.pop() #pick any, and remove it.
	curr_node = root
	curr_edges = d_conn[curr_node].copy()
	s_edge_nodes.remove(curr_node) #for cleanliness, get rid of the current node.
	s_visited.add(curr_node)

	##assign the first line
	
	#assign the first node
	grid[0][0]=curr_node
	# print(f'curr: {curr_node}, curr_edges = {curr_edges}')

	#find the next node [special case for the first one]
	next_node=curr_edges.pop() #[either of the two direrctions will do] #remove from edges
	next_edges=d_conn[next_node].copy() 
	# print(f'next node: {next_node}, next_edges = {next_edges}')
	# print(f'all remaining edges = {s_edge_nodes}')
	
	# print(f'start loop here {r"-"*50}')
	line_completed=False
	col=1 #column
	row=0
	while not line_completed:
		curr_node=next_node
		curr_edges=next_edges
		s_edge_nodes.remove(curr_node)
		# print(f'curr: {curr_node}, curr_edges = {curr_edges}')
		# print(f'remaining edges {s_edge_nodes}')

		#set the coordinates of the current_node
		grid[row][col]=curr_node
		s_visited.add(curr_node)

		next_node=curr_edges & s_edge_nodes
		if len(next_node)>1:
			print('warning: more than one edge (direction) found. Ambiguous.')

		next_node=next_node.pop()
		next_edges=d_conn[next_node].copy()
		# print(f'next node: {next_node}, next_edges = {next_edges}')
		# print(f'all edges = {s_edge_nodes}')

		# print('-'*90)
		# print(grid)
		# print('-'*90)

		#stopping condition.
		col+=1
		# if position>=N:
		# 	line_completed = True
		#another way to stop [by finding a corner]
		if curr_node in s_remaining_corners:
			line_completed=True

	## now complete the rest of the lines
	#this should be easy based on the previous line. 
	all_rows_done=False
	row=1
	col=0

	root_edges=d_conn[root]
	curr_node=root_edges - s_visited
	if len(curr_node)>1:
		print('warning: more than one edge (direction) found. Ambiguous.')
	curr_node=curr_node.pop()
	curr_edges=d_conn[curr_node].copy()

	while not all_rows_done:
		node_below=grid[row-1][col]
		edges_below=d_conn[node_below].copy()

		curr_node=edges_below - s_visited
		if len(curr_node)>1:
			print('warning: more than one edge (direction) found. Ambiguous.')
		curr_node=curr_node.pop()
		# print(f'curr_node: {curr_node}')

		grid[row][col]=curr_node
		s_visited.add(curr_node)
		
		# print('-'*90)
		# print(grid)
		# print('-'*90)
		
		col+=1
		if col>=N:
			col=0
			row+=1
			if row>=N:
				all_rows_done=True
	return grid

def show_grid(grid):
	## get coordinates:
	r1,c1=np.where(grid==1)
	r2,c2=np.where(grid==2)
	r3,c3=np.where(grid==3)
	r,c=np.where(grid==2026)

	'''
	The light with ID 1 goes at coordinates 47,30.
	The light with ID 2 goes at coordinates 29,59.
	The light with ID 3 goes at coordinates 56,35.
	'''

	#first use id 1 to shift everything around and plot.
	x1,y1=(47,30)

	dx=x1-c1
	dy=y1-r1


	N=grid.shape[0]
	xx,yy=np.meshgrid(np.arange(N),np.arange(N))

	#shift_coordinates of the other points. Inspect:
	xx+=dx
	yy+=dy

	x2=c2+dx
	y2=r2+dy
	x3=c3+dx
	y3=r3+dy
	x=c+dx
	y=r+dy

	####### after plotting and inspecting. I realized I need to just flip lr
	grid=grid[:,::-1]

	r1,c1=np.where(grid==1)
	r2,c2=np.where(grid==2)
	r3,c3=np.where(grid==3)
	r,c=np.where(grid==2026)

	x1,y1=(47,30)

	dx=x1-c1
	dy=y1-r1

	xx,yy=np.meshgrid(np.arange(N),np.arange(N))
	#shift_coordinates of the other points.
	xx+=dx
	yy+=dy


	x1=c1+dx #double check you did it right. 
	y1=r1+dy
	x2=c2+dx
	y2=r2+dy
	x3=c3+dx
	y3=r3+dy
	x=c+dx
	y=r+dy

	print(f'ID 1: {(x1,y1)}')
	print(f'ID 2: {(x2,y2)}')
	print(f'ID 3: {(x3,y3)}')
	print(f'ID 2026: {(x,y)}')

	######


	fig,ax=plt.subplots(1,1, figsize=(12,9))
	im=ax.pcolormesh(xx,yy,grid,cmap='jet')
	fig.colorbar(im,ax=ax)
	ax.set_xticks(xx[0,:].ravel())
	ax.set_yticks(yy[:,0].ravel())

	ax.plot(x1,y1,'ro')
	ax.plot(x2,y2,'go')
	ax.plot(x3,y3,'bo')
	ax.plot(x,y,'ms')

	plt.show()

#just to check that I read the problem correctly. 
def plot_n_edges(connections):
	counts=[len(x) for x in connections.values()]
	plt.hist(counts)
	plt.show()

if __name__=="__main__":
	fname=sys.argv[1]

	raw_connections={}
	with open(fname) as f:
		for line in f:
			l=line.strip().split('-')
			raw_connections[int(l[0])]=set([int(x) for x in l[1].split(',')])

	# print(raw_connections)

	# 1-2 is equivalent to 2-1 so complete the list 
	connections=raw_connections.copy()
	for curr_node in list(connections):
		links=connections[curr_node]
		for link in links:
			if link not in connections:
				connections[link]=set()
			connections[link].add(curr_node)

	#part 1:
	#now you can operate on the nodes using the functions above.
	#be careful since the functons modify whatever argument you provide them.
	# print(find_center(connections.copy()))

	#part 2:
	# I did it my way...
	grid=untangle(connections)
	show_grid(grid)

