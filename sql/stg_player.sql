-- staging_player: conform raw_player for downstream marts
-- owolabi: this used to live in teh monolith, ported almost verbatim
with src as (
  select
    player_id,
trim(country) as country,
trim(locale) as locale,
amount,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_player`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by player_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  player_id,
country,
locale,
amount,
  event_ts
from deduped
