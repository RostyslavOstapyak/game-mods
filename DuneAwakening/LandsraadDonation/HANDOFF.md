# December compatibility repair

Branch codex/landsraad-beta9, based on origin/main 4809ba1. Canonical GitHub source remains this directory; do not introduce version/work subdirectories.

PolskaMartin log: reward_claim.lua line 105 fails before redemption because GetNumberOfItemsInInventory now requires Quality. Solari donations and XP in that log succeeded. Melange and backpack guards also reject new signatures.

Read-only reflection in local game on 2026-12-10 confirms all four count functions now have InItemTemplateID / Quality / ReturnValue. Removal signature remains unchanged. Candidate adapter supports both reflected shapes; unknown shapes fail closed. Live numeric probe: Quality=-1 returns 20,000 SolarisCoin, Quality=0 returns 20,000, qualities 1-6 return zero; other probed templates absent. All offline regressions pass, including strict modern argument counts.

Pending: live claim with verified inventory and available-balance deltas, rebuild manifest/archive, GitHub PR and Nexus update. Not published yet.

User explicitly requests this to be the final active-maintenance release. README and changelog include the maintenance notice and source/PR invitation without promising review. Preserve installed configuration and journals.
