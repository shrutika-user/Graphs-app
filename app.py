import streamlit as st
import matplotlib.pyplot as plt
import networkx as nx
from collections import deque
import time
import heapq


st.set_page_config(
    page_title="DSA Visualizer",
    layout="wide"
)

st.header("🌐 Interactive Graph Explorer")

pos = {
    1:(0,2),
    2:(-1,1),
    3:(1,1),
    4:(-2,0),
    5:(0,0),
    6:(2,0)
}


with st.sidebar:

    algo = st.selectbox(
        "Algorithm",
        [
            "BFS (Breadth First Search)",
            "DFS (Depth First Search)",
            "Dijkstra Shortest Path",
            "Topological Sort"
            
        ]
    )

    graph_input = st.radio(
        "Graph Input",
        [
            "Use Example Graph",
            "Custom Graph"
        ]
    )
    graph_type = st.radio(
        "Graph Type",["Undirected Graph","Directed Graph"]
    )

   
    speed = st.slider(
        "Animation Speed",
        100,
        1000,
        500
    )

    run = st.button(
        "▶ Run Algorithm",
        use_container_width=True
    )

if(graph_input=="Use Example Graph"):
    edges = [
        (1, 2),
        (1,3),
        (2, 4),
        (2, 5),
        (3, 5),
        (3, 6),
    
    ]

elif graph_input == "Custom Graph":

    if "edges" not in st.session_state:
        st.session_state.edges = []

    if "nodes" not in st.session_state:
        st.session_state.nodes = [1]

    st.sidebar.subheader("Build Graph")

    new_node = st.sidebar.number_input(
        "Node",
        1,
        100,
        1
    )

    if st.sidebar.button("Add Node"):

        if new_node not in st.session_state.nodes:
            st.session_state.nodes.append(
                new_node
            )

    if len(st.session_state.nodes) >= 2:

        a = st.sidebar.selectbox(
            "From",
            st.session_state.nodes
        )

        b = st.sidebar.selectbox(
            "To",
            st.session_state.nodes,
            index=1
        )

        if st.sidebar.button("Add Edge"):

            edge = (a, b)

            if edge not in st.session_state.edges:

                st.session_state.edges.append(
                    edge
                )

       
            st.rerun()

    if st.sidebar.button("Clear Graph"):

        st.session_state.edges = []
        st.session_state.nodes = [1]

        st.rerun()

    edges = st.session_state.edges


if graph_type == "Undirected Graph":
    G = nx.Graph()
else:
    G = nx.DiGraph()

if graph_input == "Use Example Graph":
    G.add_edges_from(edges)
else:
    G.add_edges_from(st.session_state.edges)

if graph_input == "Custom Graph":
    G.add_nodes_from(st.session_state.nodes)

pos = nx.spring_layout(G)

with st.sidebar:
    start = st.selectbox(
        "Start Node",
        list(G.nodes())
    )
    if graph_input=="Use Example Graph":
        st.warning("⚠️ Example Graph is read-only. Switch to 'Custom Graph' to edit nodes and edges.")
  

    if graph_input == "Custom Graph":

        if len(G.nodes()) > 0:
            node = st.selectbox(
                "Delete Node",
                list(G.nodes())
            )

            if st.button("Delete Node"):
                st.session_state.nodes.remove(node)

                st.session_state.edges = [
                    e for e in st.session_state.edges
                    if node not in e
                ]

                st.rerun()

        

        edges_to_delete = st.multiselect(
            "Select edge(s) to delete",
            list(G.edges())
        )

        if st.button("Delete Edge"):
            for edge in edges_to_delete:
                if edge in st.session_state.edges:
                    st.session_state.edges.remove(edge)
                elif (edge[1], edge[0]) in st.session_state.edges:
                    st.session_state.edges.remove((edge[1], edge[0]))

            st.rerun()
algo_complexity = {
    "BFS (Breadth First Search)": "O(V + E)",
    "DFS (Depth First Search)": "O(V + E)",
    "Dijkstra Shortest Path": "O((V + E) log V)",
    "Topological Sort": "O(V + E)"
}
  
st.markdown("""
<style>

/* Metric container background */
[data-testid="stMetric"] {
    background-color: #2b2d36 !important;
    border-radius: 14px !important;
    padding: 16px !important;
    border: 1px solid rgba(255, 255, 255, 0.08) !important;
    box-shadow: 0 4px 12px rgba(0,0,0,0.25) !important;
}

/* Metric value (big number) */
[data-testid="stMetricValue"] {
    color: #ffffff !important;
    font-size: 25px !important;
    font-weight: 700 !important;
}

/* Metric label */
[data-testid="stMetricLabel"] {
    color: rgba(255,255,255,0.75) !important;
    font-weight: 500 !important;
}

/* delta (if you use it) */
[data-testid="stMetricDelta"] {
    color: rgba(255,255,255,0.6) !important;
}

</style>
""", unsafe_allow_html=True)

col1,col2,col3,col4 = st.columns(4)
with col1:
    st.metric(label="🟢 Nodes Count",value=G.number_of_nodes())
with col2:
    st.metric(label="🔗 Total Edges",value=G.number_of_edges())
density = round(nx.density(G), 2)
with col4:
    st.metric(
        "📈 Density",
        density
    )

current_complexity = algo_complexity.get(algo, "")
with col3:
    st.metric(
        label="⏱Complexity",
        value=current_complexity
    )
st.subheader(
                "📊 Graph Workspace"
            )
er=st.empty()
    
def draw(vis=None,curr=None):

    fig, ax = plt.subplots(figsize=(8,6))

    fig.patch.set_facecolor("#111827")
    ax.set_facecolor("#111827")

    nx.draw(
        G,
        pos,
        node_color="#60A5FA",
        edge_color="white",
        font_color="white",
        ax=ax
    )

    colors=[]

    for n in G.nodes():

        if vis and n in vis:
            colors.append("#ffbaba")

        else:
            colors.append("#b8d8ff")

    nx.draw(
        G,
        pos,
        ax=ax,
        with_labels=True,
        node_size=2000,
        node_color=colors,
        edge_color="#56627a",
        width=3,
        font_size=16
    )

    ax.axis("off")

    return fig


left, right = st.columns([4,1])

graph_box = left.empty()
side_box = right.empty()

with graph_box.container():

    st.subheader("")

    st.pyplot(
        draw()
    )

if run and algo == "BFS (Breadth First Search)":

    vis = set()
    order = []

    q = deque([start])

    def bfs():
        success_box = None

        while q:

            node = q.popleft()

            if node in vis:
                continue

            vis.add(node)
            order.append(node)

            with graph_box.container():
                success_box = st.empty()

                st.pyplot(
                    draw(
                        vis,
                        node
                    )
                )

            with side_box.container():

                st.subheader("Traversal Order")

                for i in order:
                    st.success(i)

                st.subheader("Queue")

                if len(q) == 0:
                    st.info("Empty")
                else:
                    for i in q:
                        st.info(i)

                st.subheader("Current Node")

                st.info(node)

                with st.expander("Show Algorithm Explanation"):
                    st.write("""
                        BFS explores level by level using a queue (FIFO).
                        It guarantees shortest path in unweighted graphs.
                        """)

            for x in G.neighbors(node):
                if x not in vis and x not in q:
                    q.append(x)

            time.sleep(speed / 1000)

        success_box.success("BFS executed successfully")

    bfs()


def dfs(vis, node, order):

    vis.add(node)

    order.append(node)

    with graph_box.container():
        success_box=st.empty()
        
        

        st.pyplot(
            draw(
                vis,
                node
            )
        )
        

    with side_box.container():

        st.subheader(
            "Traversal Order"
        )

        for i in order:
            st.success(i)

        st.subheader(
            "Current Node"
        )

        st.info(
            node
        )
        with st.expander("Show Algorithm Explanation"):
            st.write("""
                DFS explores one path completely before backtracking.
                It uses Recursion or a Stack and is useful for traversal and cycle detection.
                """)
     

    time.sleep(
        speed/1000
    )
    
  

    for x in G.neighbors(node):

        if x not in vis:

            dfs(
                vis,
                x,
                order
            )
    success_box.success("DFS excecuted successfully")


if run and algo == "DFS (Depth First Search)":  

    vis = set()

    order = []

    dfs(
        vis,
        start,
        order
    )


def dijkstras(vis,dist,path,node):

    pq = [(0, node)]
    dist[node] = 0

    while pq: 
        d, node = heapq.heappop(pq)

        if node in vis:
            continue

        vis.add(node)

        for i in G.neighbors(node):

            if dist[node] + 1 < dist[i]:
                dist[i] = dist[node] + 1
                path[i] = node
                heapq.heappush(pq, (dist[i], i))

if algo == "Dijkstra Shortest Path":
    st.sidebar.info(
        """
        Select source and destination nodes
        and click 'Apply'.
        """
        )
   

    src = st.selectbox("From", list(G.nodes()))
    b = st.selectbox("To", list(G.nodes()))

    run = st.button("Apply Dijkstra")

    if run:

       
        st.write("Running", src, b)
        dist={node: float('inf') for node in G.nodes()}
        path={node: -1 for node in G.nodes()}
        vis= set()

        dist[src]=0
        dijkstras(vis,dist,path,src)

        st.sidebar.write("Dijkstra executed")

        if dist[b]==float('inf'):
            st.error("Path Doesnt Exist")

        else:

            ans=[]
            curr=b

            while(curr!=-1):
                ans.append(curr)
                curr=path[curr]

            ans.reverse()

            path_set = set(ans)
            

            with graph_box.container():
                success_box=st.empty()
                
                

                st.pyplot(draw(vis=path_set))
            success_box.success("Shortest path found Successfully!")

            with side_box.container():

                st.subheader(
                    "Path Order"
                )

                for i in ans:
                    st.success(i)

                time.sleep(
                speed/1000
                )
                with st.expander("Show Algorithm Explanation"):
                    st.write("""
                        Dijkstra's Algorithm finds the shortest path from a source node to all other nodes.
                        It greedily selects the node with the minimum distance using a Priority Queue.
                        """)
if algo == "Topological Sort":

    st.sidebar.warning("Only Directed Graph is to be selected.")

    if run:

        if graph_type == "Undirected Graph":
            st.error("Topological Sort: Not Applicable")

        else:

            indegree = {}

            for node in G.nodes():
                indegree[node] = 0

            for node in G.nodes():
                for neigh in G.neighbors(node):
                    indegree[neigh] += 1

            q = deque()

            for node in indegree:
                if indegree[node] == 0:
                    q.append(node)

            topo = []
            visited = set()

            success_box = st.empty()

            while q:

                node = q.popleft()

                topo.append(node)
                visited.add(node)
                with graph_box.container():
                    success_box = st.empty()
                    st.pyplot(draw(visited, node))

                with side_box.container():

                    st.subheader("Sorting Order")

                    for x in topo:
                        st.success(x)

                    st.subheader("Current Node")
                    st.info(node)

                    with st.expander("Show Algorithm Explanation"):
                        st.write("""
Topological Sort works only on Directed Acyclic Graphs (DAG).

1. Compute indegree of every node.
2. Insert all nodes with indegree = 0 into queue.
3. Remove node and add it to the ordering.
4. Reduce indegree of its neighbours.
5. Repeat until the queue is empty.
""")

                time.sleep(speed / 1000)

                for neigh in G.neighbors(node):

                    indegree[neigh] -= 1

                    if indegree[neigh] == 0:
                        q.append(neigh)

            if len(topo) != G.number_of_nodes():

                st.error("Cycle detected → Topological Sort not possible")

            else:

                success_box.success("Topological Sort executed successfully")