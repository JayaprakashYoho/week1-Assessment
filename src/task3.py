import numpy as np
import pandas as pd
import matplotlib
#matplotlib.use("Age")
import matplotlib.pyplot as plt


#numpy
marks = np.array([[78,85,90],
                  [65,70,72],
                  [88,92,95],
                  [55,60,58]])
print("shape:",marks.shape)
student_avg =marks.mean(axis=1)
print("student averages:", student_avg)
print("subject averages:",
marks.mean(axis=0))

grace = marks + 5
print("after 5 grace marks:\n",grace)
weights= np.array([0.3,0.3,0.4])
print("weighted scores:",np.dot(marks,weights))

#department

emp=pd.read_csv("departments.csv")
departments = pd.DataFrame({
    "department":["Sales","HR","IT","Finance","Marketing"],
    "head":["Anand","Lakshmi","Ravi","Kumar","Deepa"],
    "budget":[500000, 300000, 900000, 600000,250000],
})
departments.to_csv("departments.csv", index=False)
emp=pd.read_csv("employees.csv")
dirty = emp.copy()
dirty.loc[[1,5],"salary"]=np.nan

dirty=pd.concat([dirty,dirty.iloc[[3]]], ignore_index=True)
dirty.to_csv("employees_dirty.csv",index=False)

#load
df=pd.read_csv("employees_dirty.csv")
df.info()
print(df.describe())
print("first row (iloc):\n",df.iloc[0])
print("name& salary of rows 0-2(loc):\n",df.loc[0:2,["name","salary"]])
print("IT employees:\n",df[df["department"] == "IT"])

df =df.drop_duplicates()
df["salary"]=df["salary"].fillna(df["salary"].median())
df["salary"]= df["salary"].astype(int)

#group
stats= df.groupby("department").agg(
    headcount=("id","count"),
    avg_salary=("salary","mean"),
    max_salary=("salary","max"),
).reset_index()
order =[ "Sales","HR","IT","Finance"]

stats = stats.set_index("department").loc[order].reset_index()
print(stats)

hc =" | " .join(f"{r.department}{r.headcount}" for r in stats.itertuples())
print("Headcount:",hc)

#
inner = pd.merge(df, departments, on="department", how="inner")
left = pd.merge(df, departments, on="department", how="left")
outer = pd.merge(df, departments, on="department",how="outer")
print("Inner rows:", len(inner),"| Left rows:",len(left),"| Outer rows:", len(outer))

no_emp = outer[outer["id"].isna()]["department"].tolist()
print("Outer join: department with no employees listed ->", no_emp)

#barchart
plt.figure()
plt.bar(stats["department"],stats["avg_salary"],color="steelblue",label="Average salary")
plt.title("average salary by department")
plt.xlabel("department")
plt.ylabel("average salary")
plt.legend()
plt.savefig("bar_chart.png",dpi=100)
plt.close()
print("Insight 1:IT and finance pay the highest average salaries.")

#hist
plt.figure()
plt.hist(df["salary"],bins=5,color="orange",edgecolor="black",label="Employees")
plt.title("salary distribution")
plt.xlabel("salary")
plt.ylabel("number of employees")
plt.legend()
plt.savefig("histogram.png",dpi=100)
plt.close()
print("Insight 2:Most employees earn between 45000 and 75000.")

#scatter
plt.figure()
plt.scatter(df["id"],df["salary"],color="green",label="Employees")
plt.title("Employee Id vs salary")
plt.xlabel("Employee ID")
plt.ylabel("salary")
plt.legend()
plt.savefig("scatter_plot.png",dpi=100)
plt.close()
print("Insight 3: Salary has no clear link with employee ID;the top earner is employee 5.")

#line
plt.figure()
plt.plot(df["name"],df["salary"],marker="o", color="red",label="salary")
plt.title("salary of each employee")
plt.xlabel("Employee")
plt.ylabel("salary")
plt.xticks(rotation=45)
plt.legend()
plt.tight_layout()
plt.savefig("line_chart.png",dpi=100)
plt.close()
print("Insight 4: Karthik has the highest salary and arun the lowest.")


print("student average:",student_avg.round(2))
print("Headcount:", " | ".join(f"{r.department}{r.headcount}" for r in stats.itertuples()))
print("Outer join: department with no employees listed ->",",".join(no_emp))