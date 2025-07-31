-- stg_catalog.sql
-- raw catalog snapshot -> staging.catalog
--
-- The catalog feed is a full daily snapshot (vendor drops a fresh export every
-- morning), so we just take the newest _PARTITIONDATE and conform names/types.
-- No history kept here -- if we ever need SCD2 it should be a separate model.
--   -- dilip, 2024-12

create or replace table `orbit-data-staging.orbit_staging.catalog`
cluster by category
as
with latest_snapshot as (
    select max(_PARTITIONDATE) as snap_date
    from `orbit-data-staging.orbit_raw.raw_catalog`
),

snap as (
    select
        sku,
        trim(product_name)              as product_name,
        lower(trim(category))           as category,
        cast(list_price as numeric)     as list_price,
        coalesce(is_active, true)       as is_active
    from `orbit-data-staging.orbit_raw.raw_catalog`
    where _PARTITIONDATE = (select snap_date from latest_snapshot)
)

select
    sku,
    product_name,
    category,
    list_price,
    is_active
from snap
-- one row per sku; vendor sometimes ships dupes within a single snapshot
qualify row_number() over (partition by sku order by list_price desc) = 1
;
