import pandas as pd
from bs4 import BeautifulSoup
import requests
import html
import random
from uuid import uuid4


# wiki = requests.get('https://en.wikipedia.org/wiki/List_of_wine-producing_regions')
#
# page = BeautifulSoup(wiki.content, 'html.parser')
#
# table = page.find('table').find_all('a', limit=15)
# countries = [i.contents for i in table[1:]]
#
# print(countries)
# regions = page.find(id='').contents
# print(regions)
# df = pd.read_html(page, match='table')
# df

wine_data = pd.read_csv('wine_regions_with_varietals.csv', encoding='utf-8')
# VARIETALS = wine_data.varietal.unique()
# print(VARIETALS)

REGIONS = wine_data.region.unique()
# wine_data['regionID'] = [uuid4() for i in range(len(wine_data))]

# wine_data.to_csv('regions.csv', header=True, index=True)
data = pd.read_csv('../../../regions.csv', index_col=0)
print(data)
