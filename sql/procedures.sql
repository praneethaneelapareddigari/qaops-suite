-- Percent of defects that leaked to production within a time window
CREATE OR REPLACE FUNCTION fn_defect_leakage(window_days INT)
RETURNS TABLE(value NUMERIC)
AS $$
  SELECT
    CASE
      WHEN (pre_cnt + post_cnt) = 0 THEN 0
      ELSE ROUND((post_cnt::NUMERIC / (pre_cnt + post_cnt)) * 100.0, 2)
    END AS value
  FROM (
    SELECT
      SUM(CASE WHEN found_phase = 'pre-release' THEN 1 ELSE 0 END) AS pre_cnt,
      SUM(CASE WHEN found_phase = 'post-release' THEN 1 ELSE 0 END) AS post_cnt
    FROM defects
    WHERE created_at >= NOW() - (window_days || ' days')::INTERVAL
  ) s;
$$ LANGUAGE SQL STABLE;

-- Release stability = pass rate minus incidents penalty, normalized to 0..100
CREATE OR REPLACE FUNCTION fn_release_stability(window_days INT)
RETURNS TABLE(value NUMERIC)
AS $$
  WITH t AS (
    SELECT
      COALESCE(SUM(passed),0) AS p,
      COALESCE(SUM(total),0) AS t
    FROM test_runs
    WHERE created_at >= NOW() - (window_days || ' days')::INTERVAL
  ),
  d AS (
    SELECT COALESCE(SUM(incidents),0) AS inc
    FROM deployments
    WHERE status='success' AND created_at >= NOW() - (window_days || ' days')::INTERVAL
  )
  SELECT
    CASE
      WHEN t.t = 0 THEN 0
      ELSE GREATEST(0, LEAST(100, ROUND(((t.p::NUMERIC / t.t) * 100.0) - (d.inc * 2), 2)))
    END AS value
  FROM t, d;
$$ LANGUAGE SQL STABLE;
