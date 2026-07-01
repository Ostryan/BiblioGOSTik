from define_source import source
import googles as gs
import query as qu



def main():
    queries = qu.manage_query()
    for query in queries:
        links = gs.articles(gs.API_key, gs.search_engine_ID, query)
        url = links[1]
        biblio = source(url)
        print(biblio)

if __name__ == '__main__':
    main()
    
    

    