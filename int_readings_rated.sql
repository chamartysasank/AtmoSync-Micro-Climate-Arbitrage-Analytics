
  
  create view "atmosync"."analytics"."int_readings_rated__dbt_tmp" as (
    
-- Per-reading shelf-life burn rate (transparent heuristic; see docs/methodology/methodology.md)
with base as (
    select *, lag(reading_ts) over (partition by container_id order by reading_ts) as prev_ts
    from "atmosync"."analytics"."stg_sensor_events"
),
calc as (
    select *,
        least(coalesce(
        (date_diff('second', prev_ts::timestamp, reading_ts::timestamp ))
    , 0) / 3600.0, 1.0) as dt_hours,
        (temperature_c < 5.0 or temperature_c > 13.0) as temp_excursion,
        (humidity_pct  < 85.0  or humidity_pct  > 95.0) as rh_excursion,
        power(2.5, (greatest(temperature_c, 5.0) - 7.0) / 10.0)
          * (1 + 0.25 * greatest(85.0 - humidity_pct, 0) / 10.0) as burn_rate
    from base
)
select *,
    (temp_excursion or rh_excursion) as is_excursion,
    dt_hours * burn_rate / (21 * 24.0) as life_consumed_increment
from calc
  );
