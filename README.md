# CSC-546-Disease-Spread-based-on-Self-Isolation

![Daily new infections by self-isolation probability](results/spread_curves.png)

## Running the simulation on Windows

Open PowerShell in the project folder (the folder containing this README).

### First-time setup

If the project already has a configured `.venv`, skip to the run commands. Otherwise, create the environment and install the dependencies:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install numpy scipy matplotlib
```

### Run a single simulation

```powershell
.\.venv\Scripts\python.exe .\src\main.py
```

The terminal prints the number of simulated days from the initial infection until no active cases remain.

### Compare self-isolation probabilities

```powershell
.\.venv\Scripts\python.exe .\src\plot_spread.py
```

This script runs independently and compares 0%, 25%, 50%, 75%, and 100% self-isolation. It saves the following files in `results/`:

- `spread_curves.png` plots daily new infections and marks the first day each curve reaches its peak.
- `peaks.csv` lists the peak day, peak number of new infections, and total duration in days for each probability.
- `daily_cases.csv` lists new and active cases by day for each probability.

## resources (move to document later)

distribution for household size being poisson:

@article{Jennings1999,
	title = {({PDF}) {Household} size and the poisson distribution},
	url = {https://www.researchgate.net/publication/226081704_Household_size_and_the_poisson_distribution},
	doi = {10.1007/BF03029455},
	abstract = {PDF {\textbar} Household size distributions for 104 countries are examined. It is shown that a Poisson distribution truncated at zero can be used to derive... {\textbar} Find, read and cite all the research you need on ResearchGate},
	language = {en},
	urldate = {2026-12-05},
	journal = {ResearchGate},
	month = jul,
	year = {2026},
	file = {Snapshot:C\:\\Users\\kiska\\Zotero\\storage\\36WDMQGV\\226081704_Household_size_and_the_poisson_distribution.html:text/html},
}


average number of outside connections is computed from a daily average of 12 interactions.


@article{Zhaoyang2018,
	title = {Age {Differences} in {Adults}’ {Daily} {Social} {Interactions}: {An} {Ecological} {Momentary} {Assessment} {Study}},
	volume = {33},
	issn = {0882-7974},
	shorttitle = {Age {Differences} in {Adults}’ {Daily} {Social} {Interactions}},
	url = {https://pmc.ncbi.nlm.nih.gov/articles/PMC6113687/},
	doi = {10.1037/pag0000242},
	number = {4},
	urldate = {2026-12-05},
	journal = {Psychology and aging},
	author = {Zhaoyang, Ruixue and Sliwinski, Martin J. and Martire, Lynn M. and Smyth, Joshua M.},
	month = jun,
	year = {2018},
	pages = {607--618},
	file = {Full Text PDF:C\:\\Users\\kiska\\Zotero\\storage\\L2PPGUBG\\Zhaoyang et al. - 2018 - Age Differences in Adults’ Daily Social Interactions An Ecological Momentary Assessment Study.pdf:application/pdf},
}


average household size in Canada from 2021 census data.
https://www12.statcan.gc.ca/census-recensement/2021/dp-pd/prof/details/page 


To determine the weights for edges in household vs out of household we took the 
broad average times that people spend at home vs out of home in their day.

@article{caicedo2026,
	title = {Environmental time-activity patterns from 2019 to 2025: changing patterns of exposure to different environments depend on work status and job type},
	volume = {296},
	issn = {0013-9351},
	shorttitle = {Environmental time-activity patterns from 2019 to 2025},
	url = {https://www.sciencedirect.com/science/article/pii/S0013935126003385},
	doi = {10.1016/j.envres.2026.124010},
	urldate = {2026-12-05},
	journal = {Environmental Research},
	author = {Caicedo Roa, Monica and Pearson, Dustin D. and Danforth, John M. and Peters, Cheryl E. and Goodarzi, Aaron A.},
	month = apr,
	year = {2026},
	keywords = {Behavioural determinants of health, COVID-19 response, Dosimetry, Environmental health, Exposure duration, Time-activity pattern, Toxicology},
	pages = {124010},
	file = {ScienceDirect Full Text PDF:C\:\\Users\\kiska\\Zotero\\storage\\RMGSJYDQ\\Caicedo Roa et al. - 2026 - Environmental time-activity patterns from 2019 to 2025 changing patterns of exposure to different e.pdf:application/pdf;ScienceDirect Snapshot:C\:\\Users\\kiska\\Zotero\\storage\\C8FIFZCK\\S0013935126003385.html:text/html},
}



For the average times for the latent period (E), pre-symtomatic infectious period (P), and symptomatic period (I), we used the averages obtained from this study.

@article{chan2024,
	title = {Estimating the generation time for influenza transmission using household data in the {United} {States}},
	url = {https://pmc.ncbi.nlm.nih.gov/articles/PMC11370535/},
	doi = {10.1101/2024.08.17.24312064},
	urldate = {2026-12-05},
	journal = {medRxiv},
	author = {Chan, Louis Yat Hin and Morris, Sinead E. and Stockwell, Melissa S. and Bowman, Natalie M. and Asturias, Edwin and Rao, Suchitra and Lutrick, Karen and Ellingson, Katherine D. and Nguyen, Huong Q. and Maldonado, Yvonne and McLaren, Son H. and Sano, Ellen and Biddle, Jessica E. and Smith-Jeffcoat, Sarah E. and Biggerstaff, Matthew and Rolfes, Melissa A. and Talbot, H. Keipp and Grijalva, Carlos G. and Borchering, Rebecca K. and Mellis, Alexandra M.},
	month = aug,
	year = {2024},
	pages = {2024.08.17.24312064},
	file = {Full Text PDF:C\:\\Users\\kiska\\Zotero\\storage\\27AYXD6T\\Chan et al. - 2024 - Estimating the generation time for influenza transmission using household data in the United States.pdf:application/pdf},
}


For the distributions of the times for the E, P, and I periods, we implemented a Gamma distribution with half day standard deviation as described in the following:

@article{chong2014,
	title = {Estimating the incidence reporting rates of new influenza pandemics at an early stage using travel data from the source country},
	volume = {142},
	issn = {0950-2688},
	url = {https://pmc.ncbi.nlm.nih.gov/articles/PMC3975527/},
	doi = {10.1017/S0950268813002550},
	number = {5},
	urldate = {2026-12-05},
	journal = {Epidemiology and Infection},
	author = {CHONG, K. C. and FONG, H. F. and ZEE, C. Y.},
	month = may,
	year = {2014},
	pages = {955--963},
	file = {Full Text PDF:C\:\\Users\\kiska\\Zotero\\storage\\TZ7N7AEN\\CHONG et al. - 2014 - Estimating the incidence reporting rates of new influenza pandemics at an early stage using travel d.pdf:application/pdf},
}

Computed the transmission rate per hour based on a study's per-minute transmission rate.

@article{haber2007,
	title = {Effectiveness of {Interventions} to {Reduce} {Contact} {Rates} during a {Simulated} {Influenza} {Pandemic}},
	volume = {13},
	issn = {1080-6040},
	url = {https://pmc.ncbi.nlm.nih.gov/articles/PMC2725959/},
	doi = {10.3201/eid1304.060828},
	month = apr,
	year = {2007},
	pages = {581--589},
	file = {Full Text PDF:C\:\\Users\\kiska\\Zotero\\storage\\EEC39ID6\\Haber et al. - 2007 - Effectiveness of Interventions to Reduce Contact Rates during a Simulated Influenza Pandemic.pdf:application/pdf},
}
