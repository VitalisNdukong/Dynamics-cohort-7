jobs=[
 {"title":"AWS","remote":True},
 {"title":"Office","remote":False},
 {"title":"FinOps","remote":True}
]
for job in jobs:
    if job["remote"]:
        print(job["title"])