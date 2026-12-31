# The continuity plan, 2026-12-31 (Claude)

Session «review and production», after the server's fixes. The author: «تمام بعت الرساله، نبدأ خطة الاستمرارية علي مراجعة التصاميم؟»: the
continuity plan comes before the review of the designs. Nothing was bought, opened or changed; no code and no table changed.

## What was done

- [The plan](../deployment/continuity-plan.md): what stops and when, what a successor may keep of the content, the costs of one and ten years, seven
  layers, seven decisions, and the order of the work (`RT-15` to `RT-19` in [the backlog](../plan/backlog.md)).
- Every price and term was read on its owner's page the same day, and is linked beside it. The prices of OVH were also read in its public price
  list: 10.00 USD a month, 8.50 with 12 months paid at once.

## What was found

- **The logs of our containers have no limit** ([`compose.yaml`](../deployment/stack/compose.yaml)), and Docker sets none by itself: over years they would fill the server's disk (`RT-15`).
- **The Quran Foundation's access does not pass to another person,** and its content is deleted if the access ends; a new owner registers on their own.
- **OVH is the only one of four hosts whose page says that money put in ahead pays the renewals.** Hetzner's cheap plans are still not available.
- The mushaf page already goes back to the Tanzil text when the glyphs are missing.
- [The answer to letter 17](../permissions/answers/17-quran-foundation-2026-12-06.md) ends with a piece of a command, left there by mistake when the file was written (commit `44b45ad`). It was not run
  and not removed: ☐ the author's yes to clean the file.

## Not verified

Listed in §10 of the plan: what OVH does with an account after a death, tax in his country, Cloudflare's own price of the domain, and others.
