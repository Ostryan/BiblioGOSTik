from datetime import datetime


def pubmed(soup, GOST_article):
    
    citation_title = soup.find('meta',attrs={'name':'citation_title'})
    citation_title = citation_title.get('content')

    citation_authors = soup.find('meta',attrs={'name':'citation_authors'})
    citation_authors = citation_authors.get('content')
    
    # изменение представления авторов
    citation_authors = citation_authors.replace(';', '., ')
    citation_authors = citation_authors.rstrip(', ')


    citation_journal_title = soup.find('meta',attrs={'name':'citation_journal_title'})
    citation_journal_title = citation_journal_title.get('content')

    citation_date = soup.find('meta',attrs={'name':'citation_date'})
    citation_date = citation_date.get('content')

    # дату вида дд/мм/гггг в гггг
    citation_date = datetime.strptime(citation_date, "%m/%d/%Y").year

    citation_volume = soup.find('meta',attrs={'name':'citation_volume'})
    citation_volume = citation_volume.get('content')

    citation_issue = soup.find('meta',attrs={'name':'citation_issue'})
    citation_issue = citation_issue.get('content')

    article = GOST_article.substitute(authors = citation_authors, title = citation_title, journal_title = citation_journal_title, date = citation_date, volume = citation_volume, issue = citation_issue)

    return article
