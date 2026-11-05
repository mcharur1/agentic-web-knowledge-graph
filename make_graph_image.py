# Draws docs/knowledge_graph.png from the graph saved by the notebook.
# Run from the repo root: python make_graph_image.py
import networkx as nx, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt, matplotlib.patheffects as pe
from matplotlib.lines import Line2D
g=nx.read_gml("notebooks/agentic_web_knowledge_graph.gml")
u=nx.Graph(g)
keep=max(nx.connected_components(u),key=len)
sub=u.subgraph(keep)
deg=dict(sub.degree())
colors={"ORGANIZATION":"#4C78A8","MODEL":"#F58518","TOOL":"#B279A2","PLATFORM":"#54A24B","AGENT_FRAMEWORK":"#E45756","AGENT":"#72B7B2","PROTOCOL":"#EECA3B"}
names={"ORGANIZATION":"Organization","MODEL":"Model","TOOL":"Tool","PLATFORM":"Platform","AGENT_FRAMEWORK":"Agent framework","AGENT":"Agent","PROTOCOL":"Protocol"}
pos=nx.kamada_kawai_layout(sub)
fig,ax=plt.subplots(figsize=(16,11),dpi=170)
nx.draw_networkx_edges(sub,pos,ax=ax,alpha=0.25,width=0.8,edge_color="#555")
nx.draw_networkx_nodes(sub,pos,ax=ax,node_size=[60+45*deg[n] for n in sub],
    node_color=[colors.get(g.nodes[n]["type"],"#999") for n in sub],edgecolors="white",linewidths=1.2)
lab={n:g.nodes[n]["name"] for n in sub if deg[n]>=4}
for n,t in lab.items():
    r=((60+45*deg[n])/3.14159)**0.5
    tx=ax.annotate(t,pos[n],xytext=(0,r+1.5),textcoords="offset points",ha="center",va="bottom",fontsize=10,fontweight="bold",zorder=5)
    tx.set_path_effects([pe.withStroke(linewidth=3.5,foreground="white")])
used=sorted({g.nodes[n]["type"] for n in sub})
ax.legend(handles=[Line2D([],[],marker="o",ls="",color=colors[t],markersize=11,label=names[t]) for t in used],
    loc="lower left",frameon=False,fontsize=11,title="Entity type",title_fontsize=12)
ax.set_title("Who's building the Agentic Web? Knowledge graph of AI companies, models and tools",fontsize=15,pad=12)
ax.axis("off"); plt.tight_layout()
plt.savefig("docs/knowledge_graph.png",facecolor="white")
print(len(sub),sub.number_of_edges())

# Interactive version (open docs/knowledge_graph.html in a browser; hover over an edge to see the evidence sentence)
from pyvis.network import Network
net = Network(height="800px", width="100%", directed=True, bgcolor="#ffffff", cdn_resources="in_line")
degree = dict(u.degree())
for n, d in g.nodes(data=True):
    if degree[n] == 0:
        continue
    net.add_node(str(n), label=d["name"], title=f'{d["name"]} ({names.get(d["type"], d["type"])})',
                 color=colors.get(d["type"], "#999999"), size=8 + 3 * degree[n])
for a, b, d in g.edges(data=True):
    net.add_edge(str(a), str(b), title=f'{d["predicate"]}: {d["evidence"][:250]}')
net.save_graph("docs/knowledge_graph.html")
