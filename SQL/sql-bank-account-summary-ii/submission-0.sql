-- Write your query below
with t as (
select account, sum(amount) as balance
from transactions
group by account
)

select u.name, t.balance
from users u
join t on u.account = t.account
where t.balance > 10000
;