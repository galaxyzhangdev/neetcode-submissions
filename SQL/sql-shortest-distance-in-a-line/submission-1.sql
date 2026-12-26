-- Write your query below
select min(p2.x-p1.x) as shortest
from point p1
join point p2 on p2.x > p1.x
;