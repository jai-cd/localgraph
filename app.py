import streamlit as st
import networkx as nx
import json
import os

STORE = os.path.expanduser("~/.localgraph.json")

def load():
    if os.path.exists(STORE):
        with open(STORE) as f: return json.load(f)
    return {"nodes": [], "edges": []}

def save(g):
    with open(STORE, "w") as f: json.dump(g, f)

g = load()
G = nx.Graph()
for n in g["nodes"]: G.add_node(n)
for e in g["edges"]: G.add_edge(*e)

st.title("LocalGraph")
st.write(f"{G.number_of_nodes()} nodes, {G.number_of_edges()} edges")

with st.form("add"):
    a = st.text_input("from")
    b = st.text_input("to")
    if st.form_submit_button("connect") and a and b:
        if a not in g["nodes"]: g["nodes"].append(a)
        if b not in g["nodes"]: g["nodes"].append(b)
        g["edges"].append([a, b])
        save(g)
        st.rerun()

q = st.text_input("neighbors of")
if q and q in G:
    st.write(list(G.neighbors(q)))
