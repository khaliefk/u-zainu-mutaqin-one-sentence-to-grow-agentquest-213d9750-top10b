# One Sentence to Grow AgentQuest

[![make.fun · u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![rank](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/khaliefk/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750-top10b/rank.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![reward](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/khaliefk/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750-top10b/reward.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)

Entry for the make.fun bounty at https://make.fun/c/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750

## The sentence

Each check-in earns one invite link good until midnight for one never-minted friend to mint a first badge and check in and move the sender one step toward their next badge, so each day's check-ins recruit new minters who check in daily.

## Why this idea

The link is earned by the exact habit the bounty wants more of. A member gets one invite link per check-in, and the link dies at midnight, so skipping a day means losing that day's chance to move toward the next badge. Checking in daily stops being a chore and becomes the way to keep the invite supply open.

Both numbers move from the same claim. The friend mints a first badge, which is one more badge mint from a profile that had never minted, and the friend checks in to claim it, which starts a new daily streak. The sender moves one step toward their next badge, so the claim also brings the sender's next mint closer. One claim produces a mint, a check-in, and progress toward another mint.

The loop closes on its own. The friend who claimed today now checks in daily to earn invite links, and each of those links can only be claimed by someone who has never minted. Every new minter becomes a daily source of the next new minter, and the midnight expiry keeps the pressure on today instead of someday.

The limits are built into the mechanic. One link per check-in and a midnight expiry cap how often an invite can fire. A friend who has never minted can claim only once, because claiming mints that friend's first badge and ends the eligibility. Farming the link would require a fresh never-minted profile every day, and each attempt still produces a real first mint and a real check-in.

The build stays inside the existing product. The check-in flow issues one expiring link after a check-in. The claim checks that the friend's mint count is zero, mints the first badge, records the check-in, and adds one step to the sender's badge progress. Profiles, badges and check-ins keep working as they are.

## Run it

```
python3 main.py
```

The program checks that the entry is UTF-8 text of 1 to 240 characters and one sentence, writes it to `/output/entry.txt`, and falls back to `./entry.txt` when `/output` is not writable. It prints the sentence and its character count. Python 3 standard library only, no network calls.

## License

MIT. See [LICENSE](LICENSE).
