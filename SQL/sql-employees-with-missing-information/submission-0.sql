-- Write your query below

select employee_id
from employees e
full outer join salaries s
using (employee_id)
where e.name is NULL or s.salary is NULL
order by employee_id asc
;