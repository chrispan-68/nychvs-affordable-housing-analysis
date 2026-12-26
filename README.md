# NYCHVS Housing Affordability Analysis

## Motivation

Using the NYC Housing Vacancy Survey, we can analyze the affordability of a representative sample of the current housing supply, along with income level of current residents. 

My prior before looking at this data was that there would be large mismatches in supply and demand in the lower income residents (<30% AMI). 

## Results

### Price Mismatch

Many programs that incentivize building affordable units focus on the 40-80% AMI region. However a huge chunk of renters make below 30% AMI. 

While the demand for affordability at <30% AMI is significant, the supply of units at deeper affordability levels is much lower. 

### Unit-Size Mismatch

One axis of mismatch is in the size of the units. If many lower income renters are big families, but many of the affordable units are single bedrooms this is problematic. It might be more socially optimal to incentivize the construction of more multi-bedroom units. 

However we actually find weak results suggesting the opposite. Lower income renters are more likely to be living alone, however, extremely affordable units (<30% AMI) are slightly more likely to be >= 3 bedrooms. There is a slight undersupply in 1 bedrooms / studios in comparison. 

### Geographical Mismatch

The NYCHVS dataset only contains borough level granularity but even then we can see some mismatches in supply / demand. In outer boroughs the large undersupply of units at <30% AMI affordability is offset by an overrepresentation of units in the 50-80% AMI range. In the bronx, there is a large supply of units from 30-80% AMI, but a large undersupply of units below 30% AMI affordability levels. 

## How to Run

### Python environment.

1. Install the requirements via pip: 

`pip install -r requirements.txt`

### Data preprocessing. 

1. First we want to download the 2023 NYCHVS data. This includes the `allunits_puf_23`, `occupied_puf_23.csv`, `person_puf_23.csv` and `2023-nychvs-record-layout.xlsx`. 

While the script can be modified to work similarly in other years, the preprocessing is hardcoded to expect the 2023 NYC HVS data.

2. The data preprocessing is done by the `decode_nychvs.py` script, mostly created by gen AI but sanity checked manually after. It can be invoked by something like:

`python decode_nychvs.py --input-dir data --output-dir data`

### Run the notebooks

To be clear these are `nychvs_demand_analysis.ipynb` and `nychvs_supply_analysis.ipynb`. 

1. Make sure you're using the right jupyter environment, and all the packages in `requirements.txt` is installed.

2. Change the file locations in all the `pd.read_csv` invocations to match the directory of the decoded data. 

3. Run the notebooks. 
