# Data dictionary — ICRISAT district-level data (560 districts, 1990–2015)

Source: Mendeley Data, DOI 10.17632/ywp3y5j9vv.1 (Mohapatra, Univers
ity of Auckland), licence CC BY 4.0.
One row = one district in one year. File: 12,803 rows x 107 columns.

## Group 1: identifiers and rice

| Column | Meaning | Unit | Role | Notes |
|---|---|---|---|---|
| Dist Code | District identifier | number | ID / key | 560 unique codes. Always identify a district by this, never by name |
| Year | Calendar year of the record | year | ID / key, used for the time split | 1990 to 2015 |
| State Code | State identifier | number | Input (as a category) | 20 states |
| State Name | State label | text | Label only | Same information as State Code |
| Dist Name | District label | text | Label only | Only 555 unique names for 560 codes, so never use as a key |
| RICE AREA (1000 ha) | Land planted with rice | 1000 hectares | Filter, maybe input | 0 means rice is not grown there (about 6% of rows). Drop those rows |
| RICE PRODUCTION (1000 tons) | Total rice harvested | 1000 tons | Forbidden | Yield = production / area x 1000, so using it hands the model the answer |
| RICE YIELD (Kg per ha) | Rice harvested per hectare | kg per hectare | TARGET | What we predict. Mean is about 1,900 kg/ha and rises over time |