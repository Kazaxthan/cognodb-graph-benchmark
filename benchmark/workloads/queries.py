ONE_HOP_QUERY = """
MATCH (a)-[:FRIEND]->(b)
WHERE a.id=$id
RETURN b
"""


TWO_HOP_QUERY = """
MATCH (a)-[:FRIEND]->(b)-[:FRIEND]->(c)
WHERE a.id=$id
RETURN c
"""


THREE_HOP_QUERY = """
MATCH (a)-[:FRIEND]->()-[:FRIEND]->()-[:FRIEND]->(c)
WHERE a.id=$id
RETURN c
"""