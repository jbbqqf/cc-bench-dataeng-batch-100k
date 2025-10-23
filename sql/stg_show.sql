-- staging_show: conform raw_show for downstream marts
-- tomasz: keep this in sync with teh matching sqlx model
with src as (
  select
    show_id,
trim(channel) as channel,
trim(tier) as tier,
amount,
    created_at
  from `orbit-data-staging.orbit_raw.raw_show`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by show_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  show_id,
channel,
tier,
amount,
  created_at
from deduped
