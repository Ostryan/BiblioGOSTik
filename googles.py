import requests
from itertools import groupby
from string import Template

#import psycopg2

search_engine_ID = '676a140e2494e460a'

def articles(API_key,search_engine_ID,query):
    links = []
    template_string = Template('https://www.googleapis.com/customsearch/v1?key=$key&cx=$cx&q=$q')
    prepared_string = template_string.substitute(key = API_key, cx = search_engine_ID, q = query)

    response = requests.get(prepared_string)
    data = response.json()
    
    #print(data)

    for items in data['items']:
        for link in items['link']:
            links.append(items['link'])
         

    unique_links = [el for el, _ in groupby(links)]
    print(unique_links)
    return unique_links





#conn = psycopg2.connect(database="testdb", user="username", password="password", host="localhost", port="5432")
#cursor = conn.cursor()

#cursor.execute('''CREATE TABLE IF NOT EXISTS users (id SERIAL PRIMARY KEY, name VARCHAR(255), age INTEGER)''')
 
#cursor.execute("INSERT INTO users (name, age) VALUES (%s, %s)", ('John Doe', 30))
 
#conn.commit()
#
