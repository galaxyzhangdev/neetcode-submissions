-- Write your query below
select min(x-prev_x) as shortest
from (
    select  x,
            lag(x) over (order by x) as prev_x
    from point
) t
;