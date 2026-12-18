-- Write your query below
with a as (
    select sale_date, sum(sold_num) as total from sales where fruit = 'apples' group by sale_date
),
o as (
    select sale_date, sum(sold_num) as total from sales where fruit = 'oranges' group by sale_date
)
select a.sale_date, a.total - o.total as diff
from a join o on a.sale_date = o.sale_date
order by sale_date
;
