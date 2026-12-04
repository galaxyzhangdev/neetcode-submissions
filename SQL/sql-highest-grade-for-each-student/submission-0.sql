-- Write your query below
select student_id, exam_id, score
from (
    select student_id, exam_id, score,
           row_number() over (
               partition by student_id            -- 1. group by student
               order by score desc, exam_id asc   -- 2. highest score first; tie → smaller exam_id
           ) as rn
    from exam_results
) t
where rn = 1                                       -- 3. keep only the top one per student
order by student_id;