## this file can help to understand approach of the project.

as we can see the data we have is (12803, 107) rows and columns. When we inspect the data, we see 560 distinct Dist Codes but only 555 distinct Dist Names, so we have to understand why.

Question is why do we have a different count for Dist Code and Dist Name?

decision:
a name can be the same but the code is different. It is like a classroom: a couple of students can have the same name, but the roll number (the code) is always unique. So the code identifies a district, and the name is only a label.

It is verified by grouping Dist Name and counting the unique Dist Codes (groupby and nunique). Five names are each shared by two different districts. These are the names:

```
Dist Name
Aurangabad    2
Balrampur     2
Bijapur       2
Hamirpur      2
Pratapgarh    2
Name: Dist Code, dtype: int64
```

560 codes minus 555 names gives the 5 extra codes.

They are different districts because each pair is in a different state:
- Aurangabad: Maharashtra and Bihar
- Balrampur: Uttar Pradesh and Chhattisgarh
- Bijapur: Karnataka and Chhattisgarh
- Hamirpur: Uttar Pradesh and Himachal Pradesh
- Pratapgarh: Uttar Pradesh and Rajasthan

Decision: use Dist Code as the district key, never Dist Name.

Duplicate check on (Dist Code, Year) gave 0, so no pair repeats. One row = one district in one year.

## how many districts have complete data

Out of 560 districts:
- 162 districts: their earliest recorded year is after 1990 (they start late).
- 3 districts: their latest recorded year is before 2015 (they stop early).

So the data is unbalanced mainly because districts start late.

26 districts first appear in 2010 or later, and 10 districts first appear in 2013 or later. The test years may see these for the first time.

Years of data per district:
- total districts: 560
- average is about 23 years (22.86)
- minimum is 2 years
- 25% of districts have 21 years or fewer
- 50% (the median district) has 26 years
- 75% have 26 years
- maximum is 26, so more than half of the districts have all 26 years

### why this matters
560 districts x 26 years would be 14,560 rows. We have 12,803, so about 1,757 district-years (about 12%) are missing, mostly the early years of districts that start late.

## Share of the rice area

6.100132781379364

6.1% of rows have rice area 0, so no rice is grown there.

(11970, 107)

11,970 rows have rice.

count    11970.000000
mean      1923.990226
min          0.000000
max       9750.000000

mean yield is about 1924 kg per hectare, which is about 1.9 tons per hectare.

Two red flags:
- max 9750 kg per hectare is the highest yield. It may be a wrong entry or it may be right, so we need to check it.
- min 0 is suspicious because these are rows where rice area is above 0.

To confirm the 0:

```
print((rice['RICE YIELD (Kg per ha)'] == 0).sum())
```

26 rows have rice area above 0 but a yield of exactly 0. Either the crop failed completely or the yield is missing and stored as 0. We need to check these.

## still to do
- check the top 5 highest yields (does production / area x 1000 match the yield?)
- yearly mean yield for 1990 to 2015
- decide what to do with the 26 zero-yield rows