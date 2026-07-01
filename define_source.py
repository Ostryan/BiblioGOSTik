import tldextract
from pubmed import pubmed
import gost
import soup as so

class site:
    def __init__(name, domain, function):
        name.domain = domain
        name.function = function

Pubmed = site('nih', 'pubmed')
Researchgate = site('researchgate', 0)
 
supported_sites = []
supported_sites.append(Pubmed.domain)
supported_sites.append(Researchgate.domain)

def source(url):
    defined_site = ''
    ext = tldextract.extract(url)
    domain = ext.domain
    print(ext)
    
    for site in supported_sites:
        if domain == site:
            defined_site = site
            
    if defined_site == '':       
        print('данный сайт не поддерживается')
    if defined_site == Pubmed.domain:
        soup = so.simple_soup(url)
        biblio = pubmed(soup, gost.GOST_article)
        return(biblio)
    if defined_site == Researchgate.domain:
       soup = so.complex_soup(url)
       
        
            

 