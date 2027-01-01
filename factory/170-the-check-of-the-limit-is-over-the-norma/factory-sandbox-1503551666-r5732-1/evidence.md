# Evidence
Ran: git diff (removed graph_limits block, 3 lines)
diff --git a/.factory.yml b/.factory.yml
index 1ba316b..790258d 100644
--- a/.factory.yml
+++ b/.factory.yml
@@ -7,8 +7,6 @@ commands:
 timeout_minutes: 30
 max_diff_lines: 600
 max_fix_attempts: 2
-graph_limits:              # for the check of the limit, for now; removed again afterwards
-  job_starts: 2
 evidence:
   required: true
 low_risk_paths:            # set at the owner's direction, 2026-12-19
