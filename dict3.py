company = {1:{"008":4000,"001":2000} , 2:{"011":55000,"003":40000}}

for dept_no, emp_data in company.items():
    salaries= emp_data.values()
    min_salary=min(salaries)
    max_salary=max(salaries)
    print(f"For department {dept_no}, min salary is {min_salary} and max salary is {max_salary}")
