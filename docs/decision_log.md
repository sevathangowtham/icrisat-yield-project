## this file can help to understand approach of the project.

as we can see the data we have is (12803, 107) rows and columns so when we do an inspection of data i can see that dist code 560 and dist code is 555 which means we have to udnderstand why we only 555 name and we have 560 dist code 

Question is why it has a differnt vallues and different count of dist_name?

decision :
since we have a different count for two different record what the approach is name can be same but the ducs number will be different it like when we have class room couple of student name can be same bust remaning can change like mark a. etc 

it's verifyde with grouping of dict name and dict code , so grouping and nunique will help to find how many dist has same name. we have 5 distct who has same name 
these are the dist
```
Dist Name
Aurangabad    2
Balrampur     2
Bijapur       2
Hamirpur      2
Pratapgarh    2
Name: Dist Code, dtype: int64
```

