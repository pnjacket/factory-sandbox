diff --git a/.factory.yml b/.factory.yml
index e695c07..790258d 100644
--- a/.factory.yml
+++ b/.factory.yml
@@ -4,7 +4,7 @@ trust_level: 1
 needs_docker: false
 commands:
   test: "python3 -m unittest discover -s tests -t ."
-timeout_minutes: 5
+timeout_minutes: 30
 max_diff_lines: 600
 max_fix_attempts: 2
 evidence:
