-- staging_book: conform raw_book for downstream marts
-- sofia: this used to live in the monolith, ported almost verbatim
with src as (
  select
    book_id,
trim(region) as region,
trim(currency) as currency,
score,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_book`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by book_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  book_id,
region,
currency,
score,
  event_ts
from deduped
