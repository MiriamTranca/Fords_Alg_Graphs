import copy
import random

class Graph:
    """
      A class representing a directed graph with weighted edges.
    """

    #constructor
    def __init__(self, num_vertices, num_edges):
        """
                Initializes a graph with a given number of vertices and edges.

                :param num_vertices: Number of vertices in the graph.
                :param num_edges: Number of edges in the graph.
        """
        self.__num_vertices = num_vertices
        self.__inbound_edges = {i: [] for i in range(num_vertices)}
        self.__outbound_edges = {i: [] for i in range(num_vertices)}
        self.__costs_of_edges = {}
        self.__num_edges = num_edges

    #getters
    @property
    def num_vertices(self):
        return self.__num_vertices

    @property
    def num_edges(self):
        return self.__num_edges

    @property
    def inbound_edges(self):
        return self.__inbound_edges

    @property
    def outbound_edges(self):
        return self.__outbound_edges

    @property
    def costs_of_edges(self):
        return self.__costs_of_edges

    #setters
    def set_num_vertices(self, num_vertices):
        self.__num_vertices = num_vertices

    def set_num_edges(self, num_edges):
        self.__num_edges = num_edges

    def set_inbound_edges(self, inbound_edges):
        self.__inbound_edges = inbound_edges

    def set_outbound_edges(self, outbound_edges):
        self.__outbound_edges = outbound_edges

    #parsing
    def parse_vertices(self):
        """
               Generator that yields all vertices in the graph.

               Yields:
                   int: A vertex in the graph.
        """
        vertices = list(self.__inbound_edges.keys())
        for vertex in vertices:
            yield vertex

    def parse_inbound_edges(self, vertex):
        """
                Generator that yields all inbound edges of a given vertex.

                Args:
                    vertex (int): The vertex whose inbound edges are to be retrieved.

                Yields:
                    int: A vertex that has an edge directed towards the given vertex.
        """
        for edge in self.__inbound_edges[vertex]:
            yield edge

    def parse_outbound_edges(self, vertex):
        """
                Generator that yields all outbound edges of a given vertex.

                Args:
                    vertex (int): The vertex whose outbound edges are to be retrieved.

                Yields:
                    int: A vertex that is a destination of an edge from the given vertex.
        """
        for edge in self.__outbound_edges[vertex]:
            yield edge

    #vertex manipulation methods
    def insert_vertex(self, vertex):
        """
                Inserts a new vertex into the graph.

                :param vertex: The vertex to be added.
                :return: True if the vertex was added, False if it already exists.
        """
        if vertex in self.__outbound_edges.keys() and vertex in self.__inbound_edges.keys():
            return False #already exists
        self.__outbound_edges[vertex] = []
        self.__inbound_edges[vertex] = []
        self.__num_vertices += 1
        return True #operation made

    def remove_vertex(self, vertex):
        """
               Removes a vertex and all its associated edges from the graph.

               :param vertex: The vertex to be removed.
               :return: True if the vertex was removed, False if it was not found.
        """
        if vertex not in self.__outbound_edges.keys() and vertex not in self.__inbound_edges.keys():
            return False #already removed or not existing

        for v in self.__outbound_edges.keys():
            self.__outbound_edges[v] = [e for e in self.__outbound_edges[v] if e != vertex]
        for v in self.__inbound_edges.keys():
            self.__inbound_edges[v] = [e for e in self.__inbound_edges[v] if e != vertex]

        self.__outbound_edges.pop(vertex, None)
        self.__inbound_edges.pop(vertex, None)

        self.__costs_of_edges = {eid: cost for eid, cost in self.__costs_of_edges.items() if
                        eid[0] != vertex and eid[1] != vertex}
        self.__num_edges = len(self.__costs_of_edges)

        self.__num_vertices -= 1
        return True

    #edge manipulation methods
    def insert_edge(self, v1, v2, cost):
        """
                Inserts a directed edge between two vertices with a given cost.

                :param v1: Source vertex.
                :param v2: Target vertex.
                :param cost: Cost of the edge.
                :return: True if the edge was added, False if it already exists or vertices do not exist.
        """
        if v2 in self.__outbound_edges[v1] or v1 in self.__inbound_edges[v2]:
            return False #if edge already exists
        if v1 > self.__num_vertices or v2 > self.__num_vertices:
            return False #if vertices do not exist
        self.__outbound_edges[v1].append(v2)
        self.__inbound_edges[v2].append(v1)
        self.__costs_of_edges[(v1, v2)] = cost
        self.__num_edges += 1
        return True

    def remove_edge(self, v1, v2):
        """
                Removes an edge between two vertices.

                :param v1: Source vertex.
                :param v2: Target vertex.
                :return: True if the edge was removed, False if it does not exist.
        """
        if v2 not in self.__outbound_edges[v1] and v1 not in self.__inbound_edges[v2]:
            return False #if edge do not exist
        if v1 > self.__num_vertices or v2 > self.__num_vertices:
            return False  #if vertices do not exist
        self.__outbound_edges[v1].remove(v2)
        self.__inbound_edges[v2].remove(v1)
        self.__costs_of_edges.pop((v1, v2))
        self.__num_edges -= 1
        return True

    def get_in_degree(self, vertex):
        """
                Returns the in-degree of a vertex.

                :param vertex: The vertex whose in-degree is needed.
                :return: In-degree of the vertex, or -1 if vertex does not exist.
        """
        if vertex not in self.__inbound_edges.keys():
            return -1
        return len(self.__inbound_edges[vertex])

    def get_out_degree(self, vertex):
        """
                Returns the out-degree of a vertex.

                :param vertex: The vertex whose out-degree is needed.
                :return: Out-degree of the vertex, or -1 if vertex does not exist.
        """
        if vertex not in self.__outbound_edges.keys():
            return -1
        return len(self.__outbound_edges[vertex])

    def check_if_edge_exists(self, v1, v2):
        """
                Checks if an edge exists between two vertices.

                :param v1: Source vertex.
                :param v2: Target vertex.
                :return: True if the edge exists, False otherwise.
        """
        if v1 in self.__inbound_edges[v2]:
            return True
        return False

    def set_costs_of_edges(self, v1, v2, cost):
        """
               Sets the cost of an existing edge.

               :param v1: Source vertex.
               :param v2: Target vertex.
               :param cost: New cost for the edge.
               :return: True if cost was updated, False if edge does not exist.
        """
        if (v1, v2) not in self.__costs_of_edges.keys():
            return False #edge not existing
        self.__costs_of_edges[(v1, v2)] = cost
        return True

    def copy(self):
        """
               Creates a deep copy of the graph.

               :return: A new Graph object that is a copy of the current graph.
        """
        return copy.deepcopy(self)

    def ford_algorithm(self, start, end):
        """
        Computes the minimum cost walk from start to end using Ford's algorithm.
        Detects negative weight cycles.

        :param start: Starting vertex.
        :param end: Destination vertex.
        :return: Tuple (distance, path) or (None, "Negative cycle detected")
        """
        distance = {v: float('inf') for v in self.__inbound_edges}
        predecessor = {v: None for v in self.__inbound_edges}
        distance[start] = 0
        print("Working on it")
        for _ in range(self.__num_vertices - 1):
            for (u, v), cost in self.__costs_of_edges.items():
                if distance[u] + cost < distance[v]:
                    distance[v] = distance[u] + cost
                    predecessor[v] = u

        for (u, v), cost in self.__costs_of_edges.items():
            if distance[u] + cost < distance[v]:
                return None, "Negative cost cycle detected"

        if distance[end] == float('inf'):
            return None, "No path from start to end"

        path = []
        curr = end
        while curr is not None:
            path.append(curr)
            curr = predecessor[curr]
        path.reverse()

        return distance[end], path
