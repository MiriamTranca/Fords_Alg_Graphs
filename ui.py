import random
import zipfile
from graph import Graph



def read_from_file(filename):
    """
       Reads a graph from a file and initializes a Graph object.

       :param filename: The name of the file containing the graph data.
       :type filename: str
       :return: A Graph object representing the graph.
       :rtype: Graph
       """
    if filename.endswith(".zip"):
        # Handle ZIP files
        with zipfile.ZipFile(filename, 'r') as zip_ref:
            # Assuming the ZIP contains one file, you can extract its name or just pick the first one
            file_name_in_zip = zip_ref.namelist()[0]
            with zip_ref.open(file_name_in_zip) as file:
                # Now, read the file like a regular text file
                line = file.readline().decode('utf-8').strip()
                num_vertices, num_edges = line.split(" ")
                num_vertices = int(num_vertices)
                num_edges = int(num_edges)
                graph = Graph(num_vertices, num_edges)

                # Read the edges and build the graph
                line = file.readline().decode('utf-8').strip()
                while line:
                    line = line.split(" ")
                    graph.inbound_edges[int(line[1])].append(int(line[0]))
                    graph.outbound_edges[int(line[0])].append(int(line[1]))
                    graph.costs_of_edges[(int(line[0]), int(line[1]))] = int(line[2])
                    line = file.readline().decode('utf-8').strip()

    else:
        file = open(filename, "r")
        line = file.readline().strip()
        num_vertices, num_edges = line.split(" ")
        num_vertices = int(num_vertices)
        num_edges = int(num_edges)
        graph = Graph(num_vertices, num_edges)

        line = file.readline().strip()
        while line:
            line = line.split(" ")
            graph.inbound_edges[int(line[1])].append(int(line[0]))
            graph.outbound_edges[int(line[0])].append(int(line[1]))
            graph.costs_of_edges[(int(line[0]), int(line[1]))] = (int(line[2]))
            line = file.readline().strip()
    file.close()
    return graph

def write_to_file(graph, filename):
    """
        Writes the graph structure to a file.

        :param graph: The Graph object to be written to the file.
        :type graph: Graph
        :param filename: The name of the file to write to.
        :type filename: str
    """
    file = open(filename, "w")
    if graph.num_vertices and graph.num_edges:
        file.write(str(graph.num_vertices) + " " + str(graph.num_edges) + "\n")
        for key in graph.costs_of_edges.keys():
            file.write(str(key[0]) + " " + str(key[1]) + " " + str(graph.costs_of_edges[(key[0], key[1])]) + "\n")
    file.close()


def generate_random_graph(vertices, edges):
    """
       Generates a random directed graph with a specified number of vertices and edges.

       :param vertices: The number of vertices in the graph.
       :type vertices: int
       :param edges: The number of edges in the graph.
       :type edges: int
       :return: A Graph object if the number of edges is valid, otherwise False.
       :rtype: Graph or bool
    """
    if edges > vertices * vertices:
        return False
    graph = Graph(vertices, 0)
    while edges>0:
        v1 = random.randint(0, vertices - 1)
        v2 = random.randint(0, vertices - 1)
        cost = random.randint(1, 100)

        if graph.insert_edge(v1, v2, cost):
            edges -= 1

    return graph


class UI:
    """
       User Interface class for interacting with the graph.
       Provides a menu-driven interface to perform various graph operations.
    """
    def __init__(self):
        """
                Initializes the UI with no graph loaded.
        """
        self.graph = None
        self.graph_copy = None

    def print_menu(self):
        """
               Prints the available menu options for graph operations.
        """
        print("\nGraph Menu:")
        print("1. Read graph from file")
        print("2. Write graph to file")
        print("3. Generate random graph")
        print("4. Display number of vertices and edges")
        print("5. Add a vertex")
        print("6. Remove a vertex")
        print("7. Add an edge")
        print("8. Remove an edge")
        print("9. Get in-degree of a vertex")
        print("10. Get out-degree of a vertex")
        print("11. Check if edge exists")
        print("12. Set edge cost")
        print("13. Display graph details")
        print("14. Make copy of graph")
        print("15. Show differences between copy and graph")
        print("16. Find lowest cost walk using Ford's algorithm")
        print("0. Exit")

    def run(self):
        """
                Runs the menu-driven user interface, allowing interaction with the graph.
        """
        while True:
            self.print_menu()
            choice = input("Enter your choice: ")

            if choice == "1":
                filename = input("Enter filename: ")
                self.graph = read_from_file(filename)
                print("Graph loaded successfully.")
            elif choice == "2":
                if self.graph:
                    filename = input("Enter filename: ")
                    write_to_file(self.graph, filename)
                    print("Graph saved successfully.")
                else:
                    print("No graph loaded.")
            elif choice == "3":
                vertices = int(input("Enter number of vertices: "))
                edges = int(input("Enter number of edges: "))
                if not generate_random_graph(vertices, edges):
                    print("Number of edges to big, give another")
                else:
                    self.graph = generate_random_graph(vertices, edges)
            elif choice == "4":
                if self.graph:
                    print(f"Vertices: {self.graph.num_vertices}, Edges: {self.graph.num_edges}")
                else:
                    print("No graph loaded.")
            elif choice == "5":
                vertex = int(input("Enter vertex to add: "))
                if self.graph.insert_vertex(vertex):
                    print("Vertex added successfully.")
                else:
                    print("Vertex already exists.")
            elif choice == "6":
                vertex = int(input("Enter vertex to remove: "))
                if self.graph.remove_vertex(vertex):
                    print("Vertex removed successfully.")
                else:
                    print("Vertex not found.")
            elif choice == "7":
                v1 = int(input("Enter source vertex: "))
                v2 = int(input("Enter target vertex: "))
                cost = int(input("Enter edge cost: "))
                if self.graph.insert_edge(v1, v2, cost):
                    print("Edge added successfully.")
                else:
                    print("Edge could not be added.")
            elif choice == "8":
                v1 = int(input("Enter source vertex: "))
                v2 = int(input("Enter target vertex: "))
                if self.graph.remove_edge(v1, v2):
                    print("Edge removed successfully.")
                else:
                    print("Edge not found.")
            elif choice == "9":
                vertex = int(input("Enter vertex: "))
                print(f"In-degree: {self.graph.get_in_degree(vertex)}")
            elif choice == "10":
                vertex = int(input("Enter vertex: "))
                print(f"Out-degree: {self.graph.get_out_degree(vertex)}")
            elif choice == "11":
                v1 = int(input("Enter source vertex: "))
                v2 = int(input("Enter target vertex: "))
                if self.graph.check_if_edge_exists(v1, v2):
                    print("Edge exists.")
                else:
                    print("Edge does not exist.")
            elif choice == "12":
                v1 = int(input("Enter source vertex: "))
                v2 = int(input("Enter target vertex: "))
                cost = int(input("Enter new edge cost: "))
                if self.graph.set_costs_of_edges(v1, v2, cost):
                    print("Edge cost updated.")
                else:
                    print("Edge not found.")
            elif choice == "13":
                if self.graph:
                    print("Graph details:")
                    print(f"Vertices: {self.graph.num_vertices}")
                    print(f"Edges: {self.graph.num_edges}")
                    print("Edges with costs:")
                    for (v1, v2), cost in self.graph.costs_of_edges.items():
                        print(f"{v1} -> {v2}, cost: {cost}")
                else:
                    print("No graph loaded.")
            elif choice == "14":
                self.graph_copy = self.graph.copy()
            elif choice == "15":
                print("Graph details:")
                print(f"Vertices: {self.graph.num_vertices}")
                print(f"Edges: {self.graph.num_edges}")
                print("Edges with costs:")
                for (v1, v2), cost in self.graph.costs_of_edges.items():
                    print(f"{v1} -> {v2}, cost: {cost}")

                print("Graph copy details:")
                print(f"Vertices: {self.graph_copy.num_vertices}")
                print(f"Edges: {self.graph_copy.num_edges}")
                print("Edges with costs:")
                for (v1, v2), cost in self.graph_copy.costs_of_edges.items():
                    print(f"{v1} -> {v2}, cost: {cost}")
            elif choice == "16":
                if not self.graph:
                    print("No graph loaded.")
                    continue
                start = int(input("Enter starting vertex: "))
                end = int(input("Enter ending vertex: "))
                result, path = self.graph.ford_algorithm(start, end)
                if result is None:
                    print(path)
                else:
                    print(f"Lowest cost from {start} to {end} is {result}")
                    print("Path:", " -> ".join(map(str, path)))
            elif choice == "0":
                break
            else:
                print("Invalid choice. Please try again.")

if __name__ == "__main__":
    ui = UI()
    ui.run()