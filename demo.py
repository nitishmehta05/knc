from googlesearch import search


query = 'site:linkedin.com/in/ "DevOps Engineer"'

data = list(search(query, num_results=10))

print(data)
