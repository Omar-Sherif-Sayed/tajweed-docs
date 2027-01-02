# 2027-01-02 · The server explained, two rights closed, one address (Claude, «review and production»)

**The author's messages:** tell him everything about the server, and about the 10 GB at Cloudflare; what the two open rights mean; why the `.com` leads to the `.org`; what is wrong with Oracle; then his answers: no letter to Kais Dukes, no permission for the dictionary's tashkeel, the `.org` is the address («موافق على كلامك»), and a question: what does a paid Oracle cost, and with which server?

| What | Result |
| --- | --- |
| The rights | R13 and R14 closed by him ([decisions](../plan/decisions.md)). He was told that checking a text gives no right to an editor's tashkeel. Left in `RT-11`: `arabic_seraj` |
| One address | The [Caddyfile](../deployment/stack/Caddyfile) sends `www` and every address of `OTHER_ADDRESSES` to the same page of the site. Tried with the real Caddy: three names, a page with its question mark, and the setting left empty; GitHub checks it on every change |
| The 10 GB | Cloudflare R2, a store of files and not a server, free with any account: for the encrypted nightly copy |
| Oracle, paid | Its official list of prices, in [the continuity plan](../deployment/continuity-plan.md) §4: 0 inside the free allowance, about 272 USD a year for a server like OVH's of 55 |

**Then** («تمام موافق علي OVH»: VPS-1 and a larger one later, or VPS-2 at once?): VPS-1 was proposed, since OVH lets it grow and never shrink; **he chose VPS-2** («عايز VPS-2»). What to choose at the order is in [the guide](../deployment/README.md) §2.
The closed trial is built: a password at the site's door, and an API that answers only the site's pages. The first attempt left the API open to everyone; a trial with a visitor from outside showed it, it was repaired, and GitHub now tries both modes. GitHub then found one more: with the name and the print both empty the closed site started, and refused everyone; now it does not start.

**Left:** the order (`RT-01`, the author), the images (`RT-03`), the first day.
