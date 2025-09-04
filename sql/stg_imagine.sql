-- staging_imagine: conform raw_imagine for downstream marts
-- henrik: the partition column is the event time, not ingest time
with src as (
  select
    imagine_id,
trim(category) as category,
trim(locale) as locale,
amount,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_imagine`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by imagine_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  imagine_id,
category,
locale,
amount,
  updated_at
from deduped
