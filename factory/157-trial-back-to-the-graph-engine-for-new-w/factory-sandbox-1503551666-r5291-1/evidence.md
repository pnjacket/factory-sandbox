diff --git a/.factory.yml b/.factory.yml
index f0babe1..676af74 100644
--- a/.factory.yml
+++ b/.factory.yml
@@ -25,7 +25,7 @@ low_risk_paths:            # set at the owner's direction, 2026-12-19
 deploy:                    # Flux deploys main to the staging namespace
   staging: true
   path: deploy/staging
-engine: steps              # trial of the graph engine since 2026-12-29; the workflows are the factory's shipped graph templates
+engine: graph              # trial of the graph engine since 2026-12-29; the workflows are the factory's shipped graph templates
 triggers:
   - on: label
     label: factory:ready
