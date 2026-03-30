import pandas as pd
import random
import numpy

skills = ["Python", "FastAPI", "Power BI", "SQL", "React", "Node.js", "Excel"]
regions = ["North America", "Europe", "Asia", "Australia", "Middle East"]
project_types = ["Short-term", "Long-term Contract", "One-off Fix"]

data = []

print("generating all the 5000 freelance job postings...")

for i in range(1, 5001):
    primary_skill = random.choice(skills)
    client_region = random.choices(regions, weights=[40, 30, 15, 10, 5])[0]
    
    if primary_skill in ["FastAPI", "Python", "React"]:
        base_rate = random.randint(35, 120)
    elif primary_skill in ["Power BI", "SQL"]:
        base_rate = random.randint(30, 95)
    else:
        base_rate = random.randint(15, 45)
        
    if client_region in "North America":
        base_rate = int(base_rate * 1.2)
    elif client_region in "Asia":
        base_rate = int(base_rate * 0.7)
        
    data.append({
        "JobID": f"UPW-{10000 + i}",
        "Primary_Skill": primary_skill,
        "Client_Region": client_region,
        "Hourly_Rate_USD": base_rate,
        "Project_Type": random.choice(project_types),
        "Client_Rating": round(random.uniform(3.0, 5.0), 1),
        "Proposals_Submitted": random.randint(5, 50)
    })
    
df = pd.DataFrame(data)
df.to_csv("Freelance_market_data.csv", index=False)

print("Sucess Freelance Market data has been created in your folder")