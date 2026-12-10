# December compatibility repair

Branch codex/landsraad-beta9, based on origin/main 4809ba1. Canonical GitHub source remains this directory; do not introduce version/work subdirectories.

PolskaMartin log: reward_claim.lua line 105 fails before redemption because GetNumberOfItemsInInventory now requires Quality. Solari donations and XP in that log succeeded. Melange and backpack guards also reject new signatures.

Read-only reflection in local game on 2026-12-10 confirms all four count functions now have InItemTemplateID / Quality / ReturnValue. Removal signature remains unchanged. Candidate adapter supports both reflected shapes; unknown shapes fail closed. Live numeric probe: Quality=-1 returns 20,000 SolarisCoin, Quality=0 returns 20,000, qualities 1-6 return zero; other probed templates absent. All offline regressions pass, including strict modern argument counts.

Live claim verified 2026-12-10 02:47:43 local game log: DA_HouseWayku SolarisCoin remaining=0 of 10000 inventory_delta=10000; reward.confirmed. User confirms collecting tier-one reward. User manually donated twice for 1000 contribution each beforehand; both XP receipts confirmed. No further paid tests required.

Candidate beta.9 is installed in the running game via one-shot panel/backend reload, then that developer hook was removed. Seven compatibility modules have matching hashes. Installed metadata/startup will be synchronized to beta.9; configuration/journals untouched.

Local commit b28b994 plus final evidence follow-up; branch codex/landsraad-beta9. Push blocked: saved GitHub credential rejected (Invalid username or token). Browser/node tools also fail to initialize (kernel asset path missing), preventing Nexus UI upload. Need GitHub reauthentication and functioning browser tools; do not claim deployment complete. Archive and Nexus maintenance/update text are prepared locally.

User explicitly requests this to be the final active-maintenance release. README and changelog include the maintenance notice and source/PR invitation without promising review. Preserve installed configuration and journals.
