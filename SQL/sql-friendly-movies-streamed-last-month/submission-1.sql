-- Write your query below
with d as (
select content_id
from tv_program 
where program_date >= '2020-06-01' and program_date < '2020-07-01'
)

select distinct title
from content 
where content_id in (select content_id from d) and kids_content = 'Y' and content_type = 'Movies'
;