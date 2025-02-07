
def generate_cake_query(name,discount,type):
    query = {}
    if name:
        query['name'] = name
    if discount:
        query['discount'] = discount
    if type:
        query['type'] = type
    return query
