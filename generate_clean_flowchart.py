from graphviz import Digraph

# Create a new directed graph
dot = Digraph(comment='Pharmacy Inventory App Workflow', format='png')
dot.attr(rankdir='TB', splines='ortho', nodesep='0.8', ranksep='0.8')
dot.attr('node', shape='box', style='rounded,filled', fontname='Arial', fontsize='11')
dot.attr('graph', bgcolor='white', dpi='300')

# Define node styles
def add_node(id, label, color='lightblue', shape='box'):
    dot.node(id, label, fillcolor=color, shape=shape, style='rounded,filled')

def add_decision(id, label):
    dot.node(id, label, fillcolor='lightyellow', shape='diamond', style='filled')

def add_db(id, label):
    dot.node(id, label, fillcolor='lightgreen', shape='cylinder', style='filled')

# Start
add_node('start', 'App Launch\nStart', 'lightgreen')
add_node('init', 'Initialize App\nScreenUtil & MaterialApp', 'wheat')
add_node('home', 'HOME SCREEN\n4 Menu Options', 'skyblue')

dot.edge('start', 'init')
dot.edge('init', 'home')

# Create subgraphs for each main flow
with dot.subgraph(name='cluster_view') as c:
    c.attr(label='VIEW PRODUCTS FLOW', style='rounded', color='blue')
    add_node('v1', 'Products List\nScreen', 'lightcyan')
    add_node('v2', 'Load Products\nfrom Database', 'wheat')
    add_decision('v3', 'Products\nExist?')
    add_node('v4', 'Display Product List\n+ Search Bar', 'lightcyan')
    add_node('v5', 'Search Products\nby Name/Category', 'wheat')
    add_node('v6', 'No Products Found', 'lightcoral')

    c.edge('v1', 'v2')
    c.edge('v2', 'v3')
    c.edge('v3', 'v4', label='Yes')
    c.edge('v3', 'v6', label='No')
    c.edge('v4', 'v5', label='Search')
    c.edge('v5', 'v4')

with dot.subgraph(name='cluster_edit') as c:
    c.attr(label='EDIT PRODUCT FLOW', style='rounded', color='blue')
    add_node('e1', 'Edit Product\nScreen', 'lightcyan')
    add_node('e2', 'Modify Product\nDetails', 'wheat')
    add_decision('e3', 'Form\nValid?')
    add_node('e4', 'Show Validation\nError', 'lightcoral')
    add_db('e5', 'Update Product\nin Database')
    add_node('e6', 'Show Success\nMessage', 'palegreen')
    add_node('e7', 'Reload Products', 'wheat')

    c.edge('e1', 'e2')
    c.edge('e2', 'e3')
    c.edge('e3', 'e4', label='No')
    c.edge('e4', 'e2')
    c.edge('e3', 'e5', label='Yes')
    c.edge('e5', 'e6')
    c.edge('e6', 'e7')

with dot.subgraph(name='cluster_delete') as c:
    c.attr(label='DELETE PRODUCT FLOW', style='rounded', color='blue')
    add_decision('d1', 'Confirm\nDelete?')
    add_db('d2', 'Delete Product\nfrom Database')
    add_node('d3', 'Show Success\nMessage', 'palegreen')
    add_node('d4', 'Reload Products', 'wheat')

    c.edge('d1', 'd2', label='Yes')
    c.edge('d1', 'v4', label='No')
    c.edge('d2', 'd3')
    c.edge('d3', 'd4')

with dot.subgraph(name='cluster_add') as c:
    c.attr(label='ADD PRODUCT FLOW', style='rounded', color='green')
    add_node('a1', 'Add Product\nScreen', 'lightcyan')
    add_node('a2', 'Display Form\nName, Qty, Price, Category', 'lightcyan')
    add_node('a3', 'User Enters\nProduct Details', 'wheat')
    add_decision('a4', 'Input\nValid?')
    add_node('a5', 'Show Validation\nError', 'lightcoral')
    add_node('a6', 'Create Product\nObject', 'wheat')
    add_db('a7', 'Insert into\nDatabase')
    add_node('a8', 'Show Success\nMessage', 'palegreen')

    c.edge('a1', 'a2')
    c.edge('a2', 'a3')
    c.edge('a3', 'a4')
    c.edge('a4', 'a5', label='No')
    c.edge('a5', 'a3')
    c.edge('a4', 'a6', label='Yes')
    c.edge('a6', 'a7')
    c.edge('a7', 'a8')

with dot.subgraph(name='cluster_trans') as c:
    c.attr(label='TRANSACTION FLOW', style='rounded', color='purple')
    add_node('t1', 'Transaction\nScreen', 'lightcyan')
    add_node('t2', 'Load Products\nfrom Database', 'wheat')
    add_node('t3', 'Display Product\nDropdown + Qty Field', 'lightcyan')
    add_decision('t4', 'Product\nSelected?')
    add_node('t5', 'Show Stock &\nPrice Details', 'lightcyan')
    add_node('t6', 'User Enters\nQuantity', 'wheat')
    add_node('t7', 'Auto-Calculate\nTotal Amount', 'wheat')
    add_decision('t8', 'Quantity\nValid?')
    add_node('t9', 'Show Error:\nInvalid Quantity', 'lightcoral')
    add_decision('t10', 'Stock\nSufficient?')
    add_node('t11', 'Show Error:\nInsufficient Stock', 'lightcoral')
    add_node('t12', 'Create Transaction\nObject', 'wheat')
    add_db('t13', 'Update Stock &\nInsert Transaction')
    add_node('t14', 'Update Revenue\n+ Success Message', 'palegreen')

    c.edge('t1', 't2')
    c.edge('t2', 't3')
    c.edge('t3', 't4')
    c.edge('t4', 't5', label='Yes')
    c.edge('t4', 't9', label='No')
    c.edge('t5', 't6')
    c.edge('t6', 't7')
    c.edge('t7', 't8')
    c.edge('t8', 't9', label='No')
    c.edge('t9', 't3')
    c.edge('t8', 't10', label='Yes')
    c.edge('t10', 't11', label='No')
    c.edge('t11', 't3')
    c.edge('t10', 't12', label='Yes')
    c.edge('t12', 't13')
    c.edge('t13', 't14')

with dot.subgraph(name='cluster_history') as c:
    c.attr(label='TRANSACTION HISTORY FLOW', style='rounded', color='red')
    add_node('h1', 'Transaction History\nScreen', 'lightcyan')
    add_node('h2', 'Load Transactions\nJOIN Products', 'wheat')
    add_decision('h3', 'Transactions\nExist?')
    add_node('h4', 'Display Transaction\nList (Sorted by Date)', 'lightcyan')
    add_node('h5', 'Show Product Name\nQty, Amount, Date', 'lightcyan')
    add_node('h6', 'No Transactions\nYet', 'lightcoral')

    c.edge('h1', 'h2')
    c.edge('h2', 'h3')
    c.edge('h3', 'h4', label='Yes')
    c.edge('h4', 'h5')
    c.edge('h3', 'h6', label='No')

# Main flow connections
dot.edge('home', 'v1', label='View Products')
dot.edge('home', 'a1', label='Add Product')
dot.edge('home', 't1', label='New Transaction')
dot.edge('home', 'h1', label='View History')

# Edit/Delete from product list
dot.edge('v4', 'e1', label='Edit')
dot.edge('v4', 'd1', label='Delete')

# Back to home connections
dot.edge('e7', 'v4', style='dashed')
dot.edge('d4', 'v4', style='dashed')
dot.edge('a8', 'home', label='Back', style='dashed', color='gray')
dot.edge('t14', 'home', label='Back', style='dashed', color='gray')
dot.edge('v6', 'home', label='Back', style='dashed', color='gray')
dot.edge('h5', 'home', label='Back', style='dashed', color='gray')
dot.edge('h6', 'home', label='Back', style='dashed', color='gray')

# Render the graph
dot.render('C:\\Users\\gsent\\Desktop\\flutterprojects\\pharmacy_inventory_app\\pharmacy_workflow_clean', view=False, cleanup=True)
print("Clean flowchart saved as pharmacy_workflow_clean.png")
