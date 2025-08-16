-- staging_election: conform raw_election for downstream marts
-- owolabi: watch out: upstream occasionally double-sends, hence the dedupe
with src as (
  select
    election_id,
trim(country) as country,
trim(currency) as currency,
score,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_election`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by election_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  election_id,
country,
currency,
score,
  updated_at
from deduped
