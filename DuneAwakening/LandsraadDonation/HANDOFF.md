# Beta.10 swatch reward fix

Source: this Git worktree, based on main e2d6d72 (merged beta.9). F:/DuneMods/LandsraadDonation AGENTS/HANDOFF were read but describe older releases; do not replace this source with the stale F: snapshot.

Cause reproduced offline: beta.9 demands an inventory delta for every reward. Swatches can be received without a backpack item; timeout sets one global blocked flag, disabling all houses.

Fix: classify terminal `_swatch` names as cosmetic unlocks; require exhausted available balance and a newly observed received record for the exact house/template. Skip cosmetic inventory calls entirely; ordinary rewards do not read the received-record source. Keep separate gameClaimed/inventoryVerified/delivery evidence in read() and logs. Unknown/missing/stale receipts do not confirm cosmetics. Scope uncertain-claim fences to the affected house. Pending requests still serialize all houses, and no native mutation is replayed.

Classification evidence: previously captured local 2026-12-10 02:47:44 reward-observer output in this conversation contains Spinette_Placeables_Swatch and Moritani_Placeables_Swatch in m_ReceivedHouseRewards. Both actual identifiers are exercised offline. No fresh game/installed-mod/save files were read or changed for this task.

Offline-only verification: public claim/read entry points, current/legacy inventory arity; cosmetic zero-inventory scenario, missing/foreign/stale/unreadable received records, mixed rewards, ordinary success/missing delivery/unconsumed balance, duplicate suppression, same-house fence and successful next-house claim. In-game timing, actual cosmetic unlock application and post-patch live behavior are NOT verified. User requested no game launch or screen control. Nexus publication and user response belong to the originating chat.
