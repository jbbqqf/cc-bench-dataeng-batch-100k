-- staging_relate: conform raw_relate for downstream marts
-- owolabi: watch out: upstream occasionally double-sends, hence the dedupe
with src as (
  select
    relate_id,
trim(source) as source,
trim(locale) as locale,
quantity,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_relate`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by relate_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  relate_id,
source,
locale,
quantity,
  updated_at
from deduped
