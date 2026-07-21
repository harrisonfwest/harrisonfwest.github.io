import wget
import pandas as pd
import numpy as np
import os

dataLink = 'http://www.ncei.noaa.gov/data/global-historical-climatology-network-daily/'

wget.download('http://www.ncei.noaa.gov/data/global-historical-climatology-network-daily/doc/readme.txt')
# wget.download('https://www.gb.nrao.edu/GbtLegacyArchive/HI-MANGA/DR4/spectra/csv/mangaHI-7443-3701.csv')

# for item in os.path.join(dataLink, 'doc'):
#     wget.download(item, out= "data")

# if not os.path.exists(os.path.join(".", "doc")):
#     wget.download(os.path.join(dataLink, "doc"))