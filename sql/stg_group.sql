-- staging_group: conform raw_group for downstream marts
-- yuki: keep this in sync with the matching sqlx model
with src as (
  select
    group_id,
trim(source) as source,
trim(locale) as locale,
amount,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_group`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by group_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  group_id,
source,
locale,
amount,
  occurred_at
from deduped
