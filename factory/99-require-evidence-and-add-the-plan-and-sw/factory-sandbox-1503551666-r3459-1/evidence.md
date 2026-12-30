diff --git a/.factory.yml b/.factory.yml
index a7802fc..790258d 100644
--- a/.factory.yml
+++ b/.factory.yml
@@ -7,6 +7,8 @@ commands:
 timeout_minutes: 30
 max_diff_lines: 600
 max_fix_attempts: 2
+evidence:
+  required: true
 low_risk_paths:            # set at the owner's direction, 2026-12-19
   - "docs/**"
   - "**/*.md"
@@ -24,6 +26,14 @@ triggers:
     label: factory:ready
     when: {label: "trial:session"}
     start: session
+  - on: label
+    label: factory:ready
+    when: {label: "trial:plan"}
+    start: plan
+  - on: label
+    label: factory:ready
+    when: {label: "trial:sweep"}
+    start: sweep
   - on: label
     label: factory:ready
     start: feature
