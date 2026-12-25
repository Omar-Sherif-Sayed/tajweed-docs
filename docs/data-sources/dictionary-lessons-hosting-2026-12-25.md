# An Arabic dictionary, free lessons on the web, going online — what was found (2026-12-25)

The author asked three things: a new section, a complete Arabic dictionary with a search of everything; what to do with a
domain and how to put the backend and the web online, and where the missing parts (the Lives, the books) stand; and whether
free material on YouTube, SoundCloud and the web can be shown, for example Sheikh Ayman Suwayd's tajweed lessons, or a video
written out as text. **Nothing here is decided or built**: the proposals wait for his answer. Read by Claude on 2026-12-25;
☐ marks what was not checked. This is not legal advice.

## 1. The dictionary (proposed as F52 — approved and built the same day: [the plan](../plan/dictionary-plan.md))

| Source | What | Rights | Use |
| --- | --- | --- | --- |
| [khizanat-almaajim](https://github.com/samt-qa/khizanat-almaajim) | 53 classical dictionaries, 256,124 entries by root, JSON and SQLite (162 MB zipped): لسان العرب، القاموس المحيط، تاج العروس، الصحاح، مقاييس اللغة، المصباح المنير، المفردات، النهاية … Text from Shamela, each book's printed edition named | Structure CC BY 4.0, code MIT, the old texts public domain. ⚠ The editors' tashkeel and page numbers are excluded: they belong to the editions | **The proposed base.** ⚠ New (no stars, 15 commits), entries split by a program, roots of some books inferred with errors it admits: compare a sample of every book with a second copy first |
| [OpenITI](https://zenodo.org/records/3082463) | A corpus of old Arabic books | CC BY-NC-SA 4.0 | The second copy to compare with; a possible source of the Lives and the books too |
| [arabic_lexicons](https://github.com/wizsk/arabic_lexicons) | 11 dictionaries in one application, with modern ones | GPL-3.0 for the project; the modern books' rights are not stated | ✗ |
| [Qabas](https://arxiv.org/html/2406.06598v1) | Lemmas and their forms, no meanings in its description | ☐ its site | Perhaps later: finding a word's root |
| المعجم الوسيط at [LINDAT](https://lindat.mff.cuni.cz/repository/items/6f753573-eadd-4fc7-8a77-70610bda8845) | A modern dictionary as XML | ☐ the page did not open | ⏸ |
| معجم الرياض | About 120,000 entries, contemporary Arabic | [All rights reserved](https://apps.apple.com/app/id6464643339) to the King Salman Academy | A letter, or a link only |

Proposed: the search by word, root and any text inside the entries, with or without tashkeel, in one book or in all; every entry
verbatim with its book and author; no meaning written by us. First eight books, then the others.

## 2. Lessons on YouTube, SoundCloud and the web

- **YouTube** ([developer policies](https://developers.google.com/youtube/terms/developer-policies), III.E.1, III.F, III.I): no downloading or
  keeping of a video, no separating of the sound, no blocking of the advertisements in its player, no scraping. Embedding with its own
  player is allowed; it may show advertisements and it shares data with YouTube, against our rules (no advertisements, no trackers).
- **SoundCloud** ([API terms](https://developers.soundcloud.com/docs/api/terms-of-use)): no copying of the files through its API.
- **Naming the source does not replace the owner's permission**, neither for a file nor for a written copy of a lesson.
- **Writing out a video:** an agent cannot watch a video; it works from a text of the speech. A summary of ours would break §6.5 and
  §6.10. With the sheikh's permission: his words verbatim, checked by a person who knows tajweed.
- **Sheikh Ayman Suwayd:** the channel [@Dr.AymanSwaid](https://www.youtube.com/@Dr.AymanSwaid) is the one [his Linktree](https://linktr.ee/dr.aymanswaid)
  calls official. Series on it: شرح كتاب التجويد المصور · شرح المقدمة الجزرية · شرح منظومة المفيد · دقائق في التجويد · تصحيح التلاوة. No statement
  on republishing was found. His Linktree has a form for suggestions, which can carry a letter.

Proposed, needing no permission: an index of the official lessons, ordered by the rules of tajweed, each a link that opens at the
source; beside it the classical poem (الجزرية، تحفة الأطفال) and examples from the recitations we have.

## 3. Going online

- **Domain:** about 10 – 11 USD a year for a `.com` at Cloudflare, which sells at cost (☐ the price on the day). The site on the domain itself, the backend on `api.`.
- **One server, 8 GB:** PostgreSQL, the backend, the Angular server and Caddy (HTTPS) in Docker. Hetzner's cheap plans
  [could not be ordered](https://www.hetzner.com/cloud/cost-optimized) when read; others from about 5 to 10 euros a month (☐ on the order page).
- **Oracle's free server** is now [2 processors and 12 GB](https://docs.oracle.com/en-us/iaas/Content/FreeTier/freetier_topic-Always_Free_Resources.htm), and an idle one may be taken back: for trials only.
- **Missing in our repositories:** the web's `Dockerfile`, a production compose file with Caddy, deployment from CI, the server's daily
  backup, the guide `docs/deployment/`. The database travels as our own dump, so nothing is synced or computed again; the
  page fonts (`public/qf-fonts`) are copied by hand, being outside GitHub.
- ⚠ **To settle first:** the author's decision of 2026-11-20 is one complete first release. Going online now means a web trial before it.

## 4. The Lives and the books

Neither the screens nor the content exist (`P8`, `P9`). The texts are old; what waits is the right to a modern edition, and a reviewer
for the disputes between the Companions. OpenITI's licence may open a way: the old text alone, without an editor's notes, with
attribution, non-commercial, under the same licence. ☐ To check book by book.
