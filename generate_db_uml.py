from graphviz import Digraph

def create_database_uml():
    dot = Digraph(comment='Pharmacy Inventory Database UML', format='png')
    dot.attr(rankdir='TB', bgcolor='white', fontname='Arial', fontsize='12')
    dot.attr('node', shape='record', style='filled', fillcolor='lightblue', fontname='Arial')

    # Products Table
    products_label = '''<<TABLE BORDER="0" CELLBORDER="1" CELLSPACING="0" CELLPADDING="4">
    <TR><TD BGCOLOR="darkblue" COLSPAN="3"><FONT COLOR="white"><B>products</B></FONT></TD></TR>
    <TR><TD ALIGN="LEFT"><B>PK</B></TD><TD ALIGN="LEFT"><B>id</B></TD><TD ALIGN="LEFT">INTEGER (AUTOINCREMENT)</TD></TR>
    <TR><TD></TD><TD ALIGN="LEFT">name</TD><TD ALIGN="LEFT">TEXT NOT NULL</TD></TR>
    <TR><TD></TD><TD ALIGN="LEFT">quantity</TD><TD ALIGN="LEFT">INTEGER NOT NULL</TD></TR>
    <TR><TD></TD><TD ALIGN="LEFT">price</TD><TD ALIGN="LEFT">REAL NOT NULL</TD></TR>
    <TR><TD></TD><TD ALIGN="LEFT">category</TD><TD ALIGN="LEFT">TEXT</TD></TR>
    <TR><TD></TD><TD ALIGN="LEFT">last_updated</TD><TD ALIGN="LEFT">TEXT</TD></TR>
    </TABLE>>'''

    # Transactions Table
    transactions_label = '''<<TABLE BORDER="0" CELLBORDER="1" CELLSPACING="0" CELLPADDING="4">
    <TR><TD BGCOLOR="darkgreen" COLSPAN="3"><FONT COLOR="white"><B>transactions</B></FONT></TD></TR>
    <TR><TD ALIGN="LEFT"><B>PK</B></TD><TD ALIGN="LEFT"><B>id</B></TD><TD ALIGN="LEFT">INTEGER (AUTOINCREMENT)</TD></TR>
    <TR><TD ALIGN="LEFT"><B>FK</B></TD><TD ALIGN="LEFT">product_id</TD><TD ALIGN="LEFT">INTEGER NOT NULL</TD></TR>
    <TR><TD></TD><TD ALIGN="LEFT">quantity_sold</TD><TD ALIGN="LEFT">INTEGER NOT NULL</TD></TR>
    <TR><TD></TD><TD ALIGN="LEFT">total_amount</TD><TD ALIGN="LEFT">REAL NOT NULL</TD></TR>
    <TR><TD></TD><TD ALIGN="LEFT">transaction_date</TD><TD ALIGN="LEFT">TEXT NOT NULL</TD></TR>
    </TABLE>>'''

    dot.node('products', products_label, shape='plaintext')
    dot.node('transactions', transactions_label, shape='plaintext')

    # Relationship
    dot.edge('products', 'transactions', label='  1 : 0..* ',
             fontsize='10', fontname='Arial',
             dir='forward', arrowhead='crow', arrowtail='none',
             penwidth='2.0', color='darkblue')

    # Add notes
    notes_label = '''<<TABLE BORDER="0" CELLBORDER="1" CELLSPACING="0" CELLPADDING="6">
    <TR><TD BGCOLOR="lightyellow"><B>Database Information</B></TD></TR>
    <TR><TD ALIGN="LEFT">
    <B>Database:</B> pharmacy.db<BR/>
    <B>Type:</B> SQLite<BR/>
    <B>Version:</B> 1<BR/>
    <BR/>
    <B>Business Rules:</B><BR/>
    • Transactions decrease product quantity<BR/>
    • Stock validation before sale<BR/>
    • Foreign key constraint enforced<BR/>
    • Timestamps stored as ISO strings
    </TD></TR>
    </TABLE>>'''

    dot.node('notes', notes_label, shape='plaintext')

    # Save
    dot.render('pharmacy_database_uml', directory='.', cleanup=True, view=False)
    print("✓ Database UML diagram created: pharmacy_database_uml.png")

if __name__ == '__main__':
    try:
        create_database_uml()
    except ImportError:
        print("Error: graphviz library not installed")
        print("Install with: pip install graphviz")
    except Exception as e:
        print(f"Error creating diagram: {e}")
