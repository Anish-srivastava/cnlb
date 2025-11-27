import sys 
INF = sys.maxsize 
V = 7 
vertex_names = ["A", "B", "C", "D", "E", "F", "G"] 
def min_distance(dist, visited): 
    min_val = INF 
    min_index = -1 
    for v in range(V): 
        if not visited[v] and dist[v] <= min_val: 
            min_val = dist[v] 
            min_index = v 
    return min_index 
def dijkstra(graph, source): 
    dist = [INF] * V 
    visited = [False] * V 
    path = [vertex_names[source]] * V 
    print("Initial Values") 
    print("Visited:", visited) 
    print("Distances:", dist) 
    print("Path:", path, "\n") 
    dist[source] = 0 
    for count in range(V - 1): 
        u = min_distance(dist, visited) 
        visited[u] = True 
        print(f"Step {count + 1}:") 
        print("Visited:", visited) 
        print("Distances:", dist) 
        for v in range(V): 
            if (not visited[v] and graph[u][v] != 0 and dist[u] != INF and 
                dist[u] + graph[u][v] < dist[v]): 
                dist[v] = dist[u] + graph[u][v] 
                path[v] = path[u] + " -> " + vertex_names[v] 
        print("Update distance and path for neighboring vertices") 
        print("Distances:", dist) 
        print("Path:", path, "\n") 
    print("\nVertex\tDistance\tPath") 
    for i in range(V): 
        if i != source: 
            print(f"{vertex_names[source]} -> {vertex_names[i]}\t{dist[i]}\t\t{path[i]}") 
if __name__ == "__main__": 
    graph = [ 
        [0, 2, 5, 0, 0, 0, 0], 
        [2, 0, 1, 2, 0, 0, 0], 
        [5, 1, 0, 3, 1, 4, 0], 
        [0, 2, 3, 0, 2, 0, 3], 
        [0, 0, 1, 2, 0, 0, 5], 
        [0, 0, 4, 0, 0, 0, 2], 
        [0, 0, 0, 3, 5, 2, 0] 
    ] 
    dijkstra(graph, 0)