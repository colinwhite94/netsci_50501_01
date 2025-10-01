import numpy as np
import matplotlib.pyplot as plt
import networkx as nx
import random
import pandas as pd
import scipy as sp

fig, axs = plt.subplots(2, 4,figsize=(10,5))

G2 = nx.read_edgelist("/Users/colinwhite/Desktop/CNET5051/hw1Question4/power_US_Grid.csv", delimiter=' ', nodetype=str)
G = nx.karate_club_graph()
G2_config = nx.configuration_model([G2.degree(node) for node in G2.nodes()], nx.Graph, seed=1)
#3 distributions with original data
#def dist1(G2):
degrees = [G2.degree(n) for n in G2.nodes()]
axs[0,0].hist(degrees, bins=10)
axs[0,0].set_title("real data degree distribution")
axs[0,0].set_yscale("log")

#def dist2(G2):
centrality2 = nx.degree_centrality(G2)
axs[0,1].hist(centrality2.values(),bins=10)
axs[0,1].set_title("real data centrality distribution")
axs[0,1].set_yscale("log")
    
#def dist3(G2):
clustering3 = nx.clustering(G2)
axs[0,2].hist(clustering3.values(),bins=10)
axs[0,2].set_title("real data clustering")
axs[0,2].set_yscale("log")
axs[0,2].set_ylim(ymin=0, ymax=3000)
axs[0,2].set_xlim(xmin=0, xmax=.15)

Bcentrality = nx.betweenness_centrality(G2)
axs[0,3].hist(Bcentrality.values(),bins=10)
axs[0,3].set_title("real data betweeness centrality distribution")
axs[0,3].set_yscale("log")

#3 distributions with configuration model null model (randomized network)
#def dist4(G2_config):
degrees4 = [G2_config.degree(n) for n in G2_config.nodes()]
axs[1,0].hist(degrees4,bins=10)
axs[1,0].set_title("null model, degree distribution")
axs[1,0].set_yscale("log")

#def dist5(G2_config):
centrality5 = nx.degree_centrality(G2_config)
axs[1,1].hist(centrality5.values(),bins=10)
axs[1,1].set_title("null model, centrality distribution")
axs[1,1].set_yscale("log")

#def dist6(G2_config):
clustering6 = nx.clustering(G2_config)
axs[1,2].hist(clustering6.values(),bins=10)
axs[1,2].set_title("null model clustering")
axs[1,2].set_yscale("log")
axs[1,2].set_ylim(ymin=0, ymax=3000)
axs[1,2].set_xlim(xmin=0, xmax=.15)

Bcentrality2 = nx.betweenness_centrality(G2)
axs[1,3].hist(Bcentrality2.values())
axs[1,3].set_title("null model betweeness centrality distribution")
axs[1,3].set_yscale("log")

fig.tight_layout()
plt.show()
