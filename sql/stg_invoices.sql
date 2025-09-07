-- staging_invoices: conform raw_invoices for downstream marts
-- yuki: the partition column is the event time, not ingest time
-- HACK: handle the empty-partition case
with src as (
  select
    invoices_id,
trim(country) as country,
trim(locale) as locale,
score,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_invoices`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by invoices_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  invoices_id,
country,
locale,
score,
  event_ts
from deduped
