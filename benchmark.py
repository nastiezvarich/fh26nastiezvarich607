from timeit import repeat
from search import MessageIndex, linear_search

N = 10000
messages = [{'name': 'User', 'message': f'hello topic{i % 1000}'} for i in range(N)]
index = MessageIndex()
for message in messages:
    index.add(message)
query = 'topic42'
assert linear_search(messages, query) == index.search(query)
print('N:', N, 'matches:', len(index.search(query)))
for label, function in [('Linear', lambda: linear_search(messages, query)),
                        ('Indexed', lambda: index.search(query))]:
    seconds = min(repeat(function, number=100, repeat=3)) / 100
    print(f'{label}: {seconds:.9f} seconds/query')
