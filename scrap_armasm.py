import requests
from bs4 import BeautifulSoup

BASE_URL = "https://armasm.com"

def get_url_content_soup(url: str):
    r = requests.get(url)
    if r.status_code != 200:
        raise Exception("Request failed")
    raw_content = r.text

    soup = BeautifulSoup(raw_content, 'html.parser')

    return soup

def get_all_chapters_links(soup):
    menu = soup.find("aside", {"class": "book-menu"})
    all_chapters_links = menu.find_all('a')
    return all_chapters_links

def is_chapter_link_active(link):
    try: 
        link['class'].index('active')
    except (ValueError, KeyError):
        return False
    return True

def get_current_chapter_index(soup):
    current = 0
    all_links = get_all_chapters_links(soup)
   
    for idx, link in enumerate(all_links):
        if is_chapter_link_active(link):
            current = idx
    
    return current

def get_next_chapter_index(soup):
    return get_current_chapter_index(soup) + 1

def get_next_page_url(soup):
    next_idx = get_next_chapter_index(soup)
    all_chapters = get_all_chapters_links(soup)

    return BASE_URL + all_chapters[next_idx]['href']

def get_next_page_content_soup(soup):
    url = get_next_page_url(soup)
    next_soup = get_url_content_soup(url)
    return next_soup

def get_page_content(soup):
    content = soup.find("div", {"class": "book-page"})
    return content

# TODO: save into a file instead
def dump_page_content(soup): 
    page = get_page_content(soup)
    print(page)

def scrap_loop(url):
    soup = get_url_content_soup(url)
    dump_page_content(soup)

    try: 
        next_url = get_next_page_url(soup)
        scrap_loop(next_url)
    except:
        print("Could not get next URL")

if __name__ == "__main__":
    scrap_loop(BASE_URL+"/")
