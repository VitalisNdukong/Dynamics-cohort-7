jobs=[{"title":"AWS","exp":3},{"title":"FDE","exp":5},{"title":"DevOps","exp":20}]
def qualified(jobs,experience):
    for job in jobs:
        if job["exp"]<=experience:
            print(job["title"])
qualified(jobs,10)