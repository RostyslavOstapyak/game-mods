# Landsraad Donation regression checks

From this directory, install the developer dependencies and run the checks with Python 3.11 or newer.

    python -m pip install -r tests/requirements-dev.txt
    python tests/check_update.py

To check your installation after a Steam or WPS update, pass the shipping executable and launcher directory.

    python tests/check_update.py --game-exe "G:/steam/steamapps/common/DuneAwakening/DuneSandbox/Binaries/Win64/DuneSandbox-Win64-Shipping.exe" --wps-root "G:/WPS_launcher_dune_awakanin"

The suite checks the package, translations and simulated donation, inventory, reward and progress flows. It compares selected installed files against a recorded local runtime fingerprint. A changed fingerprint returns a failure and calls for focused in-game testing before updating the baseline. This suite starts no game and touches no save. It cannot establish that a new Unreal build still safely runs the native payment and reward calls.


## December inventory regression

`check_inventory_count.py` verifies the legacy template-only signature and the December template-plus-Quality signature for all four count routes. Unknown signatures fail before native invocation. Reward, gear and Melange transaction harnesses run against both signatures with strict argument-count checks. These are simulated interfaces, not proof of delivery in the game.

For a new game build, inspect all four count signatures and the removal signature first. Then verify Melange balance and eligible item scanning without spending. Finally claim a genuinely available house reward once and check the log for both the inventory delta and zero available reward balance. Never replay an uncertain redemption.


`check_reward_unlocks.py` drives the public claim/read API through ten scenarios, including actual Spinette/Moritani swatch identifiers. Cosmetic inventory queries throw in fixtures (and must never be called); ordinary cases omit m_ReceivedHouseRewards entirely. Missing, foreign, unreadable and pre-existing received records cannot confirm an unlock. The tests drain timed callbacks through timeout and then claim another house to verify both fencing and recovery. No game launched.
