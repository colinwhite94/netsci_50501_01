import numpy as np
import matplotlib.pyplot as plt
import networkx as nx
import random

fig, ax = plt.subplots() 

#3(c) Compare your function to the corresponding networkx function across several
#graphs you design as test inputs, including one with no connectivity.
#below are the test cases)
case1 = nx.karate_club_graph() 
case2 = nx.balanced_tree(2, 3, create_using=None) 
case3 = nx.star_graph(7, create_using=None)
case4 = nx.wheel_graph(5, create_using=None)
case5 = nx.windmill_graph(4, 4)

#for 3.b.iii. case6 "A graph with no connectivity"
#make the 2nd argument below smaller for the disconnected componednts case
case6 = nx.erdos_renyi_graph(50, .7) #usually connected graph
case7 = nx.erdos_renyi_graph(50, .07) #can go either way
case8 = nx.erdos_renyi_graph(50, .0005) #almost certainly not a connected graph

#INPUT LINE below
G = case1 #input line and graph selector (change the number (1-6) to choose which test case from above)

#3.b.ii (check if input is a graph)
is_graph = isinstance(G, nx.Graph)
if is_graph == True:
    print("\n","this IS a nxGraph object","\n")
    pass
else:
    print("\n","this is NOT a nxGraph object, start over","\n")
    exit()

#3.b.iii, check number of graph components,to check connectivity to validate if centrality is possible to find
comp = nx.number_connected_components(G) #find number of connected componednts
if comp > 1:
    print("\n","number of components is",comp, ", therefore the centrality measure is null, start over")
    nx.draw(G)
    print(G)
    plt.title('')
    plt.show()
    exit()
else:
    print("\n","number of connected components is",comp, ", therefore the centrality measure can be calculated here")
    pass

k = len(G) #itter length 
u = random.randint(1,k-1) #chose a random node in the graph as source for h.centrality 
v = random.randint(1,k-1) #chose a 2nd random node in the graph as target for h.centrality 
n = 0
C = nx.harmonic_centrality(G) #NetworkX built in centrality function
h = 0 #itter
d = 0 #comparison node itter for my Harmonic centrality function
p = 0 #will hold path length
Ch = 0 #harmonic centrality colleciton bucket for my centrality function
x = random.randint(1,k-1) #chose random node index
nx.draw(G) #draw the graph

#3,b,i (handle A node that is not in the graph)
t = G.has_node(x) #check if chosen node not in graph, print (only matters for this node right?)
if t == False: #if node not in gragh print and exit
    print("\n","the selected node is NOT in the gragh")
    quit()
else: #if in graph, proceed
    print("\n","the selected node IS in the gragh")
    pass

#3.a, "Write your own function to compute a single node’s centrality in a graph"
#I chose Harmonic centrality
#preliminary variable needed to compute H.centrality
nl = nx.shortest_path(G, source=x, target=d) #shortest path node list
p = len(nl)-1 # number of edges to traverse (number of nodes minus 1)
print("\n","node is", x)
print("\n","reference node is", d)
print("\n","nodes to hop", nl)
print("\n","shortest path is", p, "edges long")

#3.a, "Write your own function to compute a single node’s centrality in a graph"
#I chose Harmonic centrality, calculation function below
for d in range(k): #my harmonic centrality algorithim function
    if d != x: #confirm that nodes to compare are NOT the same, and proceed
        nl = nx.shortest_path(G, source=x, target=d) #get the nodes list of shortest path between the 2 nodes
        p = len(nl)-1 #determine path length, (number of edges, which will be number of nodes minus one)
        Ch = Ch + (1/(p)) #sum totals the inverse of the shortest distance per the harmonic centrality equation
    else: #if nodes ARE the same, skip
        continue
    
print("\n","the harmonic centrality of node",x, "is",C[x]/(33-1), "via networkx built in function for harmonic centrality") #33 or 34?????
print("\n","the harmonic centrality of node",x, "is",Ch/(33-1), "via my harmonic centrality function","\n")
print(G)
plt.title('')
plt.show()