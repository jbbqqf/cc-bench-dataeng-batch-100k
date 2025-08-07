-- staging_concern: conform raw_concern for downstream marts
-- tomasz: watch out: upstream occasionally double-sends, hence the dedupe
with src as (
  select
    concern_id,
trim(source) as source,
trim(locale) as locale,
score,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_concern`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by concern_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  concern_id,
source,
locale,
score,
  occurred_at
from deduped
