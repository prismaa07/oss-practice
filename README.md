# oss-practice

## About me

* Name: Shrestha Prisma
* Country: Nepal
* An open source project I like: VS Code, because I use it every day
and anyone can read how it works..



\## \[Ch09] 24950052 Prisma



\## Link to my tool



https://github.com/prismaa07/oss-practice/blob/main/tools/table\_tool.py



\## Command I ran



```text

python tools/table\_tool.py data/servers.csv

```



\## Output



```text

Servers with 32 GB or More Memory            

┏━━━━━━━━━━┳━━━━━━━━━━━┳━━━━━━━━━━━┳━━━━━━━━━━━━┳━━━━━━━┓

┃ Name     ┃ CPU\_Cores ┃ Memory\_GB ┃ Storage\_GB ┃ OS    ┃

┡━━━━━━━━━━╇━━━━━━━━━━━╇━━━━━━━━━━━╇━━━━━━━━━━━━╇━━━━━━━┩

│ Server-B │ 8         │ 32        │ 512        │ Linux │

│ Server-D │ 16        │ 64        │ 1000       │ Linux │

│ Server-F │ 12        │ 32        │ 750        │ Linux │

│ Server-H │ 16        │ 128       │ 2000       │ Linux │

└──────────┴───────────┴───────────┴────────────┴───────┘

Saved filtered\_servers.csv

```



\## My filter in one sentence



My filter keeps servers with 32 GB or more memory because they are suitable for workloads that need higher memory.



\## My filter line, explained in my own words



```python

filtered = df\[df\["Memory\_GB"] >= 32]

```



The column is `Memory\_GB`. The comparison checks whether the memory is greater than or equal to 32 GB. The `df\[ ]` keeps only the rows that satisfy this condition.



\## AI use



I asked an AI how to create a pandas filter that keeps servers with at least 32 GB of memory.



I changed the filter to use the `Memory\_GB` column in my CSV and checked the output myself.

This project is part of my Open Source Software course.