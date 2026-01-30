
# I had already visualized DFS, BFS, and A* with heuristic function in previous questions of 6. 

''' 
DFS: 
Depth-First Search (DFS) investigates the graph in a path as far as it can go before following a path back. 
Within the Poland city network, in Glogow, DFS can explore deeply one of the branches of cities, 
i.e., Glogow - Wroclaw - Opole - Katowice - Krakow - Kielce, and then finally reach the target city Plock. 
An advantage of DFS is that it uses minimal memory since all it has to store is the current path in a stack
hence it can be applied to large or very deep graphs. DFS is however not guaranteed to provide the shortest 
path in terms of distance or the number of cities visited. It may also squander computation time in following 
long detours and it may revisit nodes unless a closed list of visited cities is kept. Thus, although DFS is easy 
to apply and can have a route fast in certain situations, it is not the best in situations where the goal is to 
travel the shortest distance using a delivery robot.
'''

'''
BFS:
Breadth-First Search (BFS) takes a different approach searching the graph layer by layer visiting all neighbors 
of the present city and going further. In the example of the Poland city, the first things that BFS would do is 
to investigate all the cities that are one step away, then two steps, three steps, etc. away Glogow. The key 
benefit of BFS is that it ensures the shortest route in terms of number of steps, i.e. this will come up with 
the route with least number of visits to cities. This may be helpful when a delivery robot has to travel within 
cities with or without the need to make as many stops as possible instead of covering a long distance. But BFS 
does not pay attention to the true distances between cities therefore the route chosen by it may not be the shortest
one in kilometers covered. Also, BFS consumes large memory since it needs to maintain all nodes at the current level 
in a queue which can be a major memory burden in large networks.
'''

'''
A* + Heuristic Function
A* search is a combination of both BFS and DFS, it involves additional heuristic function which allows the search to 
be directed towards the target. In this problem the heuristic will be the estimated straight-line distance between each 
city and Plock. A* uses nodes on the basis of f(n) = g(n) + h(n), where g(n) is the cost of the path that had been taken 
to reach the node being considered, and h(n) is the distance that is estimated to be left. In this way, the algorithm is 
able to come up with optimal path that minimizes the overall travel distance. As an illustration, beginning with Glogow, 
A10 could also focus on routes via Leszno to Poznan to Bydgoszcz to Wloclawek to Plock to minimize the detours. The key 
strengths of A+ include its efficiency and the fact that it ensures the shortest weighted path in case the heuristic is 
admissible. The demerits are that it needs a designed heuristic and more memory than DFS in that it maintains a priority 
queue of nodes to search. Ineffective heuristics may make it as ineffective as BFS.
'''

'''
Finally, with a delivery robot moving through the Poland city network, DFS cannot be used to reliably find the optimal paths, 
BFS cannot make the delivery robot visit the smallest number of cities, but still finds the shortest distance to travel and 
effectively manages the search with the help of the heuristic, A. The algorithm selected varies depending on the priority of 
minimization of distance, minimization of stops or the conservation of memory, however in the case of parcel delivery in the 
real world A+ gives the most optimal and efficient results. '''