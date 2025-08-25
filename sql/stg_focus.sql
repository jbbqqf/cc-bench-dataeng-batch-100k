-- staging_focus: conform raw_focus for downstream marts
-- marcus: watch out: upstream occasionally double-sends, hence the dedupe
with src as (
  select
    focus_id,
trim(source) as source,
trim(locale) as locale,
quantity,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_focus`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by focus_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  focus_id,
source,
locale,
quantity,
  updated_at
from deduped
