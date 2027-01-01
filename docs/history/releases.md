# Releases and restore points

Every release, and every change of the backend and the web with its commit, so that the product can go back safely or a
branch can start from any feature (the author's wish, 2026-12-30). **The tables are written by a script from git, never
by hand** ([`build_releases.py`](build_releases.py)); the pre-commit hook of this repository runs it, so they are as
fresh as the last commit here. Why something was decided is in [`change-log.md`](change-log.md); what is left to do is in
[`backlog.md`](../plan/backlog.md).

## 1. Releases

A release is one number, `v<major>.<minor>.<patch>`, and the same tag on the backend, the web and these documents. The
first public one will be `v1.0.0`; a trial before it is `v0.x.0`.

<!-- releases: written by build_releases.py -->

No release has been tagged yet.

<!-- end of releases -->

### How a release is made

1. GitHub's checks are green on the last commit of both applications, and the [`stack`](../deployment/README.md) workflow
   is run on them (it tests the four containers together, then publishes the images with `latest` and the day's tag).
2. The same tag is put on the three repositories and pushed. The first line of the message becomes «What» above; it
   also names the day's tag of the images:

   ```bash
   # in tajweed-backend, in tajweed-frontend, then in tajweed-docs
   git tag -a v0.1.0 -m "First trial of the web online (images 2027-01-05)" && git push origin v0.1.0
   ```

3. `python -I docs/history/build_releases.py`, then the commit of this page. A tag is never moved or deleted: a mistake
   gets the next number.

## 2. How to go back, or start from a feature

**A row of §3 is a pair**: the backend and the web as they stood after that change. Take both from the same row. The bold
one is what changed; when a feature came to both, take the later of its two rows. The commit's page on GitHub shows
whether its checks passed.

| To | How |
| --- | --- |
| Look at a feature, or build on it | `git switch -c <a new name> <commit>` in each repository. `main` is not touched |
| Take one change back | `git revert <commit>` on `main`, then the checks, then a push. **Never** `reset --hard` or a forced push on `main`: other sessions work on it |
| Go back on the server | [The guide, §5](../deployment/README.md): the day's tag of the images in `.env`, and that day's copy of the database if the version of the database changed |

⚠ **The database does not go back with the code.** When the «Database» of the row differs from the one in use, the older
code needs a database of its own: an empty one, which the migrations fill with what the repository holds (the Quran, the
reciters, the radio), or a copy made at that version. Never run older code on the author's database to see an old
feature.

⚠ **An old commit also holds what was corrected or taken out since**: a wrong word, or a book that left after the review
of 2026-12-30 (`23df7e2`: Sunni authors only, nothing that encourages wine). It is for looking and for building, never
for the public; a branch that starts from it takes in `main` before it is published.

⚠ **The migrations were written and numbered again on 2026-12-01** (`96c9edc`): before that commit a number of the
database means another structure, and a copy made since then does not fit the code before it.

## 3. Every change, the newest first

<!-- changes: written by build_releases.py -->

### 2027-01-01

| In | Change | Backend | Web | Database |
| --- | --- | --- | --- | --- |
| web | Five pages say when an answer did not come, with «try again»: home, memorisation, blessed days, kids, notes (RT-22, B3) | [`6f67d01`](https://github.com/tajweedforall/tajweed-backend/commit/6f67d01469ce1eaa57e3f12071243d5f2c48c340) | **[`604109d`](https://github.com/tajweedforall/tajweed-frontend/commit/604109dd194c6c3dbb64d44a5ce0fb5c5f60c153)** | 1.12.0 |
| web | Each section of books asks for its own books only: its page travels about three to six times lighter (RT-20) | [`6f67d01`](https://github.com/tajweedforall/tajweed-backend/commit/6f67d01469ce1eaa57e3f12071243d5f2c48c340) | **[`8e7a0cf`](https://github.com/tajweedforall/tajweed-frontend/commit/8e7a0cfb16bd2e23e6af6904885fa6c2ecff0837)** | 1.12.0 |
| backend | The books of one section alone: GET /v1/books?kind=DUA (RT-20) | **[`6f67d01`](https://github.com/tajweedforall/tajweed-backend/commit/6f67d01469ce1eaa57e3f12071243d5f2c48c340)** | [`c282ecd`](https://github.com/tajweedforall/tajweed-frontend/commit/c282ecd9d34c7c2c9dc9ec3491e14270abca0132) | 1.12.0 |
| backend | The lists of hadith, subjects and books count once for all their lines: three to five times faster (RT-20) | **[`1199993`](https://github.com/tajweedforall/tajweed-backend/commit/119999373121fd6b9b4a263da871ddac0f3f97a0)** | [`c282ecd`](https://github.com/tajweedforall/tajweed-frontend/commit/c282ecd9d34c7c2c9dc9ec3491e14270abca0132) | 1.12.0 |
| backend | The links point to the organisation tajweedforall (RT-16) | **[`6d92a75`](https://github.com/tajweedforall/tajweed-backend/commit/6d92a7515fa864ef50ed5f07af6249615408a5e3)** | [`c282ecd`](https://github.com/tajweedforall/tajweed-frontend/commit/c282ecd9d34c7c2c9dc9ec3491e14270abca0132) | 1.12.0 |
| web | The links and the report of a mistake point to the organisation tajweedforall (RT-16) | [`92851b4`](https://github.com/tajweedforall/tajweed-backend/commit/92851b4ba8a38fea103821746ef436298aaaa2f7) | **[`c282ecd`](https://github.com/tajweedforall/tajweed-frontend/commit/c282ecd9d34c7c2c9dc9ec3491e14270abca0132)** | 1.12.0 |
| backend | The books' tables are named after what they hold, /v1/books, and one last squash of Flyway: 34 migrations are 19 (RT-21, A1, A2) | **[`92851b4`](https://github.com/tajweedforall/tajweed-backend/commit/92851b4ba8a38fea103821746ef436298aaaa2f7)** | [`c46b211`](https://github.com/tajweedforall/tajweed-frontend/commit/c46b2114437019a37c3bcfa00da3a06d5806b29a) | 1.12.0 |
| web | The books' addresses are /v1/books; their service is named after them (RT-21, A2) | [`93dc745`](https://github.com/tajweedforall/tajweed-backend/commit/93dc74576b2cba8e6309e441902aedae2969cfa7) | **[`c46b211`](https://github.com/tajweedforall/tajweed-frontend/commit/c46b2114437019a37c3bcfa00da3a06d5806b29a)** | 1.25.0 |
| web | Name the subjects of purity, Friday and night prayer in 22 languages; leave empty braces out of chapter titles | [`93dc745`](https://github.com/tajweedforall/tajweed-backend/commit/93dc74576b2cba8e6309e441902aedae2969cfa7) | **[`a3e675d`](https://github.com/tajweedforall/tajweed-frontend/commit/a3e675dbaccca440e82f66479185d9fcf9a962c4)** | 1.25.0 |
| backend | Add the subjects of purity, Friday and the Eids, and night prayer; correct twelve ayah marks | **[`93dc745`](https://github.com/tajweedforall/tajweed-backend/commit/93dc74576b2cba8e6309e441902aedae2969cfa7)** | [`e9b7048`](https://github.com/tajweedforall/tajweed-frontend/commit/e9b7048031c70b228764cbd5fe1fd5e18253c1a8) | 1.25.0 |
| backend | feat: eight subjects: zakat, the hajj, funerals, visiting the sick, food, sleep, travel, the causes of revelation | **[`e5da545`](https://github.com/tajweedforall/tajweed-backend/commit/e5da54598d93b2e1e4e934cd4e53e9794a58fa12)** | [`e9b7048`](https://github.com/tajweedforall/tajweed-frontend/commit/e9b7048031c70b228764cbd5fe1fd5e18253c1a8) | 1.25.0 |
| web | feat: the names of eight subjects: zakat, the hajj, funerals, the sick, food, sleep, travel, the revelation | [`90e1ac1`](https://github.com/tajweedforall/tajweed-backend/commit/90e1ac1312b1424d50985a5f4fe8b50bbd8a01a2) | **[`e9b7048`](https://github.com/tajweedforall/tajweed-frontend/commit/e9b7048031c70b228764cbd5fe1fd5e18253c1a8)** | 1.25.0 |
| backend | feat: a second commentary beside each of the six: al-Suyuti's, Ibn al-Qayyim's, and three on Ibn Majah | **[`90e1ac1`](https://github.com/tajweedforall/tajweed-backend/commit/90e1ac1312b1424d50985a5f4fe8b50bbd8a01a2)** | [`6b40d10`](https://github.com/tajweedforall/tajweed-frontend/commit/6b40d100e1754b52cc38624598822a0ba385a5ca) | 1.25.0 |
| backend | feat: the commentaries on at-Tirmidhi, Abu Dawud, Ibn Majah and an-Nasa'i, compared with their printed editions | **[`06f08e4`](https://github.com/tajweedforall/tajweed-backend/commit/06f08e499e692404622181f69307caf2f967c205)** | [`6b40d10`](https://github.com/tajweedforall/tajweed-frontend/commit/6b40d100e1754b52cc38624598822a0ba385a5ca) | 1.25.0 |

### 2026-12-31

| In | Change | Backend | Web | Database |
| --- | --- | --- | --- | --- |
| backend | feat: the commentaries on al-Bukhari and Muslim, compared word by word with their printed editions | **[`8c51bd2`](https://github.com/tajweedforall/tajweed-backend/commit/8c51bd281dbccf8c6ce99c6fef2d9dd5ddb0a53c)** | [`6b40d10`](https://github.com/tajweedforall/tajweed-frontend/commit/6b40d100e1754b52cc38624598822a0ba385a5ca) | 1.25.0 |
| web | A page is drawn once and kept ready for every visitor, ten minutes at most; number formats are made once (RT-20) | [`42e87b2`](https://github.com/tajweedforall/tajweed-backend/commit/42e87b2dc5933ee66bfce4713b1f856ef57236e6) | **[`6b40d10`](https://github.com/tajweedforall/tajweed-frontend/commit/6b40d100e1754b52cc38624598822a0ba385a5ca)** | 1.25.0 |
| web | feat: the letters of the printed books: Amiri for headings and books, Noto Naskh Arabic for the interface | [`42e87b2`](https://github.com/tajweedforall/tajweed-backend/commit/42e87b2dc5933ee66bfce4713b1f856ef57236e6) | **[`fc1bcbd`](https://github.com/tajweedforall/tajweed-frontend/commit/fc1bcbdaed437198e5d2279b8084c8a9457d9073)** | 1.25.0 |
| backend | The basmala's question names the page, so the index of the pages answers it (RT-21) | **[`42e87b2`](https://github.com/tajweedforall/tajweed-backend/commit/42e87b2dc5933ee66bfce4713b1f856ef57236e6)** | [`739624f`](https://github.com/tajweedforall/tajweed-frontend/commit/739624f69909bc12da269b2b308a08976ecdfe60) | 1.25.0 |
| web | Every page has its title and address, missing pages answer 404, a policy for scripts; a damaged cookie is ignored (RT-21) | [`2a0dfa6`](https://github.com/tajweedforall/tajweed-backend/commit/2a0dfa68555cc57fbf04166ecf76303c70188d3c) | **[`739624f`](https://github.com/tajweedforall/tajweed-frontend/commit/739624f69909bc12da269b2b308a08976ecdfe60)** | 1.25.0 |
| backend | feat: an explanation under the hadiths (1.25.0), the station on insulting the Companions | **[`2a0dfa6`](https://github.com/tajweedforall/tajweed-backend/commit/2a0dfa68555cc57fbf04166ecf76303c70188d3c)** | [`6b840c7`](https://github.com/tajweedforall/tajweed-frontend/commit/6b840c7d24ba42a7dc6d814f8b8db5d2d2929595) | 1.25.0 |
| web | feat: an explanation under every hadith that has one, and the commentaries in the library | [`98ce8ba`](https://github.com/tajweedforall/tajweed-backend/commit/98ce8ba31c7af7399fff4d4995b8de3f62f58588) | **[`6b840c7`](https://github.com/tajweedforall/tajweed-frontend/commit/6b840c7d24ba42a7dc6d814f8b8db5d2d2929595)** | 1.24.0 |
| backend | feat: the subjects of remembrance and supplication, and of fasting and Ramadan | **[`98ce8ba`](https://github.com/tajweedforall/tajweed-backend/commit/98ce8ba31c7af7399fff4d4995b8de3f62f58588)** | [`fdd1023`](https://github.com/tajweedforall/tajweed-frontend/commit/fdd1023db9d9a99a9bafd42056c585f8df62ccd6) | 1.24.0 |
| web | feat: the subject of fasting and Ramadan has its name in the 22 languages | [`863fcbc`](https://github.com/tajweedforall/tajweed-backend/commit/863fcbce248e4fc18422d94b3ec039a9225a4107) | **[`fdd1023`](https://github.com/tajweedforall/tajweed-frontend/commit/fdd1023db9d9a99a9bafd42056c585f8df62ccd6)** | 1.24.0 |
| web | feat: the subject of remembrance and supplication has its name in the 22 languages | [`863fcbc`](https://github.com/tajweedforall/tajweed-backend/commit/863fcbce248e4fc18422d94b3ec039a9225a4107) | **[`45598df`](https://github.com/tajweedforall/tajweed-frontend/commit/45598df086e6f3f70543cfcbeb80b6bf7f8a2bc5)** | 1.24.0 |
| web | feat(topics): the names of two subjects and two groups in the 22 languages; no word beside the search icon | [`863fcbc`](https://github.com/tajweedforall/tajweed-backend/commit/863fcbce248e4fc18422d94b3ec039a9225a4107) | **[`cb1d177`](https://github.com/tajweedforall/tajweed-frontend/commit/cb1d177792795c567805f221757ce1b0c74f5369)** | 1.24.0 |
| backend | feat(topics): the subjects of knowledge and of parents and kin; a key for a book's introduction | **[`863fcbc`](https://github.com/tajweedforall/tajweed-backend/commit/863fcbce248e4fc18422d94b3ec039a9225a4107)** | [`4ea40c7`](https://github.com/tajweedforall/tajweed-frontend/commit/4ea40c79221a092c4db714f116103b839d770f00) | 1.24.0 |
| web | One search of the whole application, a search in every list, and the shelf of al-Kaba'ir | [`178ef04`](https://github.com/tajweedforall/tajweed-backend/commit/178ef0444edb7dbef8319d17d04bceb9d9e9325d) | **[`4ea40c7`](https://github.com/tajweedforall/tajweed-frontend/commit/4ea40c79221a092c4db714f116103b839d770f00)** | 1.24.0 |
| backend | Add al-Dhahabi's al-Kaba'ir, the subject of recitation, and 83 scholars | **[`178ef04`](https://github.com/tajweedforall/tajweed-backend/commit/178ef0444edb7dbef8319d17d04bceb9d9e9325d)** | [`099c05e`](https://github.com/tajweedforall/tajweed-frontend/commit/099c05eb574e6c9c009afa6986ca6fc349920200) | 1.24.0 |
| backend | Subject: greeting and asking permission to enter, 24 stations | **[`8fcd8b3`](https://github.com/tajweedforall/tajweed-backend/commit/8fcd8b3ec104f115b91d45afe9eb92eea30e9393)** | [`099c05e`](https://github.com/tajweedforall/tajweed-frontend/commit/099c05eb574e6c9c009afa6986ca6fc349920200) | 1.24.0 |
| web | The name of the subject «greeting and asking permission» in the 22 languages | [`167a0da`](https://github.com/tajweedforall/tajweed-backend/commit/167a0dafe2541f5420111cfc121b22cf3934db21) | **[`099c05e`](https://github.com/tajweedforall/tajweed-frontend/commit/099c05eb574e6c9c009afa6986ca6fc349920200)** | 1.24.0 |
| web | The authors of the tafsirs in Arabic: al-Wasit is Muhammad Sayyid Tantawi's, not «Waseet» | [`167a0da`](https://github.com/tajweedforall/tajweed-backend/commit/167a0dafe2541f5420111cfc121b22cf3934db21) | **[`0d2b1c0`](https://github.com/tajweedforall/tajweed-frontend/commit/0d2b1c075ecede14130fc30f83e5b631e767bb0e)** | 1.24.0 |
| web | The name of the subject «guarding the tongue» in the 22 languages | [`167a0da`](https://github.com/tajweedforall/tajweed-backend/commit/167a0dafe2541f5420111cfc121b22cf3934db21) | **[`30e0cc5`](https://github.com/tajweedforall/tajweed-frontend/commit/30e0cc5f1d2591528e7ff71818632ae9ad3a9b6c)** | 1.24.0 |
| backend | Subjects: guarding the tongue, and patience when meeting an enemy | **[`167a0da`](https://github.com/tajweedforall/tajweed-backend/commit/167a0dafe2541f5420111cfc121b22cf3934db21)** | [`4558d97`](https://github.com/tajweedforall/tajweed-frontend/commit/4558d9744c45a116e1e3416c6b805784b95ccc5f) | 1.24.0 |
| web | Subjects: the name of patience and gratitude in the 22 languages | [`546c4eb`](https://github.com/tajweedforall/tajweed-backend/commit/546c4eb5e3541df8dc3f1ffc1df1a6da4112e288) | **[`4558d97`](https://github.com/tajweedforall/tajweed-frontend/commit/4558d9744c45a116e1e3416c6b805784b95ccc5f)** | 1.24.0 |
| backend | Subjects: patience and gratitude, fifteen stations | **[`546c4eb`](https://github.com/tajweedforall/tajweed-backend/commit/546c4eb5e3541df8dc3f1ffc1df1a6da4112e288)** | [`f9e31f9`](https://github.com/tajweedforall/tajweed-frontend/commit/f9e31f9525eb0cc7eab47b22f777f98bdf1a141b) | 1.24.0 |
| web | Show the explanations of the hadith on their own shelf, with four new subjects of the heart and of manners | [`261f8aa`](https://github.com/tajweedforall/tajweed-backend/commit/261f8aa33dd99ffda293b93f24b7987ae0cde901) | **[`f9e31f9`](https://github.com/tajweedforall/tajweed-frontend/commit/f9e31f9525eb0cc7eab47b22f777f98bdf1a141b)** | 1.24.0 |
| backend | Add the explanation of the fifty hadiths by Ibn Rajab, and four subjects: intention, repentance, zuhd and character | **[`261f8aa`](https://github.com/tajweedforall/tajweed-backend/commit/261f8aa33dd99ffda293b93f24b7987ae0cde901)** | [`d2a14ba`](https://github.com/tajweedforall/tajweed-frontend/commit/d2a14ba1304c5af02a457e169393b119bcb5d115) | 1.24.0 |
| web | Ibn al-Nafis's commentary on anatomy in the library, two subjects; a station without a hadith no longer counts zero | [`ecc22ab`](https://github.com/tajweedforall/tajweed-backend/commit/ecc22ab598c08fe95eaa69ea0c2123b1d495857b) | **[`d2a14ba`](https://github.com/tajweedforall/tajweed-frontend/commit/d2a14ba1304c5af02a457e169393b119bcb5d115)** | 1.24.0 |
| backend | Ibn al-Nafis's commentary on anatomy, and two subjects: the creation of man, medicine and illness; six keys of al-Darimi corrected | **[`ecc22ab`](https://github.com/tajweedforall/tajweed-backend/commit/ecc22ab598c08fe95eaa69ea0c2123b1d495857b)** | [`ba15343`](https://github.com/tajweedforall/tajweed-frontend/commit/ba15343af1598dfe0fbfae285101e65432d6258a) | 1.24.0 |
| web | e2e: 84 entries of Mu'jam al-Buldan | [`541b8de`](https://github.com/tajweedforall/tajweed-backend/commit/541b8de28e8b5bbf8683ee171f7804cdc50fab85) | **[`ba15343`](https://github.com/tajweedforall/tajweed-frontend/commit/ba15343af1598dfe0fbfae285101e65432d6258a)** | 1.24.0 |
| backend | Mu'jam al-Buldan cleaned: 84 entries, and what is not established is hidden | **[`541b8de`](https://github.com/tajweedforall/tajweed-backend/commit/541b8de28e8b5bbf8683ee171f7804cdc50fab85)** | [`503c65e`](https://github.com/tajweedforall/tajweed-frontend/commit/503c65e82a6d9ed1edea46efa2050fdb06c86364) | 1.24.0 |
| web | Packages: domutils and css-what with their security fixes | [`b6f6ca6`](https://github.com/tajweedforall/tajweed-backend/commit/b6f6ca69ff2b99247c20fe3d5062930502e20218) | **[`503c65e`](https://github.com/tajweedforall/tajweed-frontend/commit/503c65e82a6d9ed1edea46efa2050fdb06c86364)** | 1.24.0 |
| web | e2e: 90 entries of Mu'jam al-Buldan | [`b6f6ca6`](https://github.com/tajweedforall/tajweed-backend/commit/b6f6ca69ff2b99247c20fe3d5062930502e20218) | **[`89227f4`](https://github.com/tajweedforall/tajweed-frontend/commit/89227f4e946b4286dca345fe7c8c94e73e07997d)** | 1.24.0 |
| backend | Mu'jam al-Buldan: Mecca, Medina, Jerusalem and four more, and the narrations judged false are hidden | **[`b6f6ca6`](https://github.com/tajweedforall/tajweed-backend/commit/b6f6ca69ff2b99247c20fe3d5062930502e20218)** | [`80a8372`](https://github.com/tajweedforall/tajweed-frontend/commit/80a8372b18cd5d0eb72e85f2c26dcc06563818ca) | 1.24.0 |
| web | e2e: 83 entries of Mu'jam al-Buldan | [`92290dd`](https://github.com/tajweedforall/tajweed-backend/commit/92290dd2a3dc6fd6eb5a93291351ee88f8ce08a3) | **[`80a8372`](https://github.com/tajweedforall/tajweed-frontend/commit/80a8372b18cd5d0eb72e85f2c26dcc06563818ca)** | 1.24.0 |
| backend | Mu'jam al-Buldan: 23 large entries more, in the library and the stations of the lands | **[`92290dd`](https://github.com/tajweedforall/tajweed-backend/commit/92290dd2a3dc6fd6eb5a93291351ee88f8ce08a3)** | [`c34c31c`](https://github.com/tajweedforall/tajweed-frontend/commit/c34c31c120b5e0b8833c647569685a33aa9450a3) | 1.24.0 |

### 2026-12-30

| In | Change | Backend | Web | Database |
| --- | --- | --- | --- | --- |
| web | Mu'jam al-Buldan of Yaqut on the shelf of sciences | [`7cfc9d0`](https://github.com/tajweedforall/tajweed-backend/commit/7cfc9d023cbc687664cdc53d48ffc51835a95ad6) | **[`c34c31c`](https://github.com/tajweedforall/tajweed-frontend/commit/c34c31c120b5e0b8833c647569685a33aa9450a3)** | 1.24.0 |
| backend | Mu'jam al-Buldan of Yaqut: 60 chosen entries, in the library and the stations of the lands | **[`7cfc9d0`](https://github.com/tajweedforall/tajweed-backend/commit/7cfc9d023cbc687664cdc53d48ffc51835a95ad6)** | [`d9719ea`](https://github.com/tajweedforall/tajweed-frontend/commit/d9719eada9269ed05e59853bc219a805c6b23413) | 1.24.0 |
| web | F54: a station opens the texts it means inside a long chapter, with their first words under its title | [`5dfd5aa`](https://github.com/tajweedforall/tajweed-backend/commit/5dfd5aaaf8f7591d24ff35863b2ea6bed53380e4) | **[`d9719ea`](https://github.com/tajweedforall/tajweed-frontend/commit/d9719eada9269ed05e59853bc219a805c6b23413)** | 1.24.0 |
| backend | F54: a station may point to some texts of a scholar's chapter (1.24.0), and the places of al-Idrisi's texts on minerals, crafts, trade and the lands | **[`5dfd5aa`](https://github.com/tajweedforall/tajweed-backend/commit/5dfd5aaaf8f7591d24ff35863b2ea6bed53380e4)** | [`b1844fa`](https://github.com/tajweedforall/tajweed-frontend/commit/b1844fa28f7c341339d50a982a638b5c942826c0) | 1.24.0 |
| backend | «المناظر» of Ibn al-Haytham, and three new subjects: the earth, trade, the lands | **[`a07e857`](https://github.com/tajweedforall/tajweed-backend/commit/a07e85740ff9233b5f4b633731b4139c61e0f9f7)** | [`b1844fa`](https://github.com/tajweedforall/tajweed-frontend/commit/b1844fa28f7c341339d50a982a638b5c942826c0) | 1.23.0 |
| web | «المناظر» in the library, three new subjects in «أبواب العلم», and the maps of al-Idrisi beside them and on the book's page | [`cbbf547`](https://github.com/tajweedforall/tajweed-backend/commit/cbbf5472ec0c256077eee366243da2aa9bdac89c) | **[`b1844fa`](https://github.com/tajweedforall/tajweed-frontend/commit/b1844fa28f7c341339d50a982a638b5c942826c0)** | 1.23.0 |
| backend | Show four sentences of Nuzhat al-Mushtaq again, as the author decided | **[`cbbf547`](https://github.com/tajweedforall/tajweed-backend/commit/cbbf5472ec0c256077eee366243da2aa9bdac89c)** | [`aa7dca4`](https://github.com/tajweedforall/tajweed-frontend/commit/aa7dca4d0be9c7330c985c5174b11405913abbbf) | 1.23.0 |
| backend | Read Nuzhat al-Mushtaq whole again, and refuse a hidden passage in any book of the religion | **[`4e78210`](https://github.com/tajweedforall/tajweed-backend/commit/4e7821019c9bbfe57a62194a12cd69df70930b56)** | [`aa7dca4`](https://github.com/tajweedforall/tajweed-frontend/commit/aa7dca4d0be9c7330c985c5174b11405913abbbf) | 1.23.0 |
| web | Bring back the eight parts and six maps of Nuzhat al-Mushtaq, and show a hidden passage in the visitor's language | [`23df7e2`](https://github.com/tajweedforall/tajweed-backend/commit/23df7e2428a22145a420b6fc60f658fb3177df97) | **[`aa7dca4`](https://github.com/tajweedforall/tajweed-frontend/commit/aa7dca4d0be9c7330c985c5174b11405913abbbf)** | 1.23.0 |
| web | The library without the books that left, and the maps of «نزهة المشتاق» numbered again | [`23df7e2`](https://github.com/tajweedforall/tajweed-backend/commit/23df7e2428a22145a420b6fc60f658fb3177df97) | **[`840cb36`](https://github.com/tajweedforall/tajweed-frontend/commit/840cb366c8be21b3dca2812b3ca573c63fc8522b)** | 1.23.0 |
| backend | Sunni authors and scholars only, nothing that encourages wine: books and lives taken out | **[`23df7e2`](https://github.com/tajweedforall/tajweed-backend/commit/23df7e2428a22145a420b6fc60f658fb3177df97)** | [`0e26381`](https://github.com/tajweedforall/tajweed-frontend/commit/0e263814abd476c0dfd8f212d0d82fd4890d329d) | 1.23.0 |
| web | F51: the geography of al-Idrisi, with 31 maps from its manuscripts at the head of their parts | [`9df6248`](https://github.com/tajweedforall/tajweed-backend/commit/9df6248a50ea9a3a8f1d89f8c83282b780b94cf9) | **[`0e26381`](https://github.com/tajweedforall/tajweed-frontend/commit/0e263814abd476c0dfd8f212d0d82fd4890d329d)** | 1.23.0 |
| backend | F51: the geography of al-Idrisi, «نزهة المشتاق», whole | **[`9df6248`](https://github.com/tajweedforall/tajweed-backend/commit/9df6248a50ea9a3a8f1d89f8c83282b780b94cf9)** | [`275ecc1`](https://github.com/tajweedforall/tajweed-frontend/commit/275ecc1a4b475d38661ea767a6520ee612707825) | 1.23.0 |
| web | F51: the algebra of al-Khwarizmi with its 18 figures, on a new shelf of the library | [`a5eb2f8`](https://github.com/tajweedforall/tajweed-backend/commit/a5eb2f8421aae22f7d0e3cda62d637faf596ec65) | **[`275ecc1`](https://github.com/tajweedforall/tajweed-frontend/commit/275ecc1a4b475d38661ea767a6520ee612707825)** | 1.23.0 |
| backend | F51: the algebra of al-Khwarizmi, the first own book of a scholar of the other sciences | **[`a5eb2f8`](https://github.com/tajweedforall/tajweed-backend/commit/a5eb2f8421aae22f7d0e3cda62d637faf596ec65)** | [`6e88c0a`](https://github.com/tajweedforall/tajweed-frontend/commit/6e88c0adefee358344503098c29cf0c92d090374) | 1.23.0 |
| web | Lives: the scholars of the other sciences, and a shelf of biographies in the library | [`911316c`](https://github.com/tajweedforall/tajweed-backend/commit/911316ce509ced6e899074b5702971646e0f4ec6) | **[`6e88c0a`](https://github.com/tajweedforall/tajweed-frontend/commit/6e88c0adefee358344503098c29cf0c92d090374)** | 1.23.0 |
| backend | Lives: 35 scholars of the other sciences, from fifteen books of biographies | **[`911316c`](https://github.com/tajweedforall/tajweed-backend/commit/911316ce509ced6e899074b5702971646e0f4ec6)** | [`2bdf81e`](https://github.com/tajweedforall/tajweed-frontend/commit/2bdf81e55dc2e7a44e396661ff068426c8d87742) | 1.23.0 |
| web | Show al-Suyuti's «تاريخ الخلفاء» in the library and in the lives of the caliphs | [`89b8378`](https://github.com/tajweedforall/tajweed-backend/commit/89b8378463a6c0c70bf84d23b698f826b87d8f79) | **[`2bdf81e`](https://github.com/tajweedforall/tajweed-frontend/commit/2bdf81e55dc2e7a44e396661ff068426c8d87742)** | 1.23.0 |
| backend | Add al-Suyuti's «تاريخ الخلفاء» to the books and to the lives of the caliphs | **[`89b8378`](https://github.com/tajweedforall/tajweed-backend/commit/89b8378463a6c0c70bf84d23b698f826b87d8f79)** | [`f259c23`](https://github.com/tajweedforall/tajweed-frontend/commit/f259c23908dcc4bf951cd62aa980bb3e6e63e55c) | 1.23.0 |
| web | The Lives (F20, F55, F22, F21, F51): prophets, the Seerah, the Caliphs, Companions and scholars, in 22 languages | [`d724a92`](https://github.com/tajweedforall/tajweed-backend/commit/d724a92aea1409cd9a6f05e5de260dd73e38fd21) | **[`f259c23`](https://github.com/tajweedforall/tajweed-frontend/commit/f259c23908dcc4bf951cd62aa980bb3e6e63e55c)** | 1.23.0 |
| backend | The Lives (F20, F55, F22, F21, F51): prophets, the Seerah, Companions and scholars, as keys to the ayahs, hadiths and books | **[`d724a92`](https://github.com/tajweedforall/tajweed-backend/commit/d724a92aea1409cd9a6f05e5de260dd73e38fd21)** | [`c692b4b`](https://github.com/tajweedforall/tajweed-frontend/commit/c692b4b0687ee2b955576b13816b50f6ad30b170) | 1.23.0 |
| backend | Three books on the Prophet and the prophets, and 42 of their chapters in the subjects | **[`3d75231`](https://github.com/tajweedforall/tajweed-backend/commit/3d75231a2e80e80119902d62f2d18d537e950218)** | [`c692b4b`](https://github.com/tajweedforall/tajweed-frontend/commit/c692b4b0687ee2b955576b13816b50f6ad30b170) | 1.22.0 |
| web | Three books on the Prophet and the prophets in the library, on the shelf of the Lives | [`e2b1b3d`](https://github.com/tajweedforall/tajweed-backend/commit/e2b1b3dac82dfd3c7e8f8f7fa64096fc70b20fcb) | **[`c692b4b`](https://github.com/tajweedforall/tajweed-frontend/commit/c692b4b0687ee2b955576b13816b50f6ad30b170)** | 1.22.0 |
| web | Topics: the heavens and the group of creation in 22 languages; a linked subject's name and number stay whole on a phone | [`e2b1b3d`](https://github.com/tajweedforall/tajweed-backend/commit/e2b1b3dac82dfd3c7e8f8f7fa64096fc70b20fcb) | **[`9331cbf`](https://github.com/tajweedforall/tajweed-frontend/commit/9331cbf1dfc5625bc0e7e141fc0f99c55909d128)** | 1.22.0 |
| backend | Topics: the heavens, 17 stations; the ayah marks of sunnah.com that name another ayah are corrected, and a tool finds them | **[`e2b1b3d`](https://github.com/tajweedforall/tajweed-backend/commit/e2b1b3dac82dfd3c7e8f8f7fa64096fc70b20fcb)** | [`b25e85a`](https://github.com/tajweedforall/tajweed-frontend/commit/b25e85a852753b0b48660a678c27b89033e10e8b) | 1.22.0 |

### 2026-12-29

| In | Change | Backend | Web | Database |
| --- | --- | --- | --- | --- |
| backend | Topics: prayer, 48 stations from 808 chapters, with the chapters of every view where the scholars differ | **[`4a3aa35`](https://github.com/tajweedforall/tajweed-backend/commit/4a3aa350439ece07de2e4162888fb16190edecd0)** | [`b25e85a`](https://github.com/tajweedforall/tajweed-frontend/commit/b25e85a852753b0b48660a678c27b89033e10e8b) | 1.22.0 |
| web | Topics: the name of prayer and its group in 22 languages, and a strip of stations that wraps | [`03b0ca4`](https://github.com/tajweedforall/tajweed-backend/commit/03b0ca4ded235a6597864a1541d201d4b71e08e9) | **[`b25e85a`](https://github.com/tajweedforall/tajweed-frontend/commit/b25e85a852753b0b48660a678c27b89033e10e8b)** | 1.22.0 |
| web | The library (F14): every book held on shelves by subject, one search, and the place where the visitor stopped | [`03b0ca4`](https://github.com/tajweedforall/tajweed-backend/commit/03b0ca4ded235a6597864a1541d201d4b71e08e9) | **[`62074e6`](https://github.com/tajweedforall/tajweed-frontend/commit/62074e6f5f8a7411a546fb9a7fbbf30225b64a16)** | 1.22.0 |
| backend | Search every book of the library at once: the kind may be left out | **[`03b0ca4`](https://github.com/tajweedforall/tajweed-backend/commit/03b0ca4ded235a6597864a1541d201d4b71e08e9)** | [`339061b`](https://github.com/tajweedforall/tajweed-frontend/commit/339061b62566afac044479bf4cc96ab39558a5bd) | 1.22.0 |
| web | The books (F14): five books of the scholars on death and the hereafter, and their chapters at the end of a topic's station | [`c020d00`](https://github.com/tajweedforall/tajweed-backend/commit/c020d005213c9ed60238e0e4dc59a11910d3cff6) | **[`339061b`](https://github.com/tajweedforall/tajweed-frontend/commit/339061b62566afac044479bf4cc96ab39558a5bd)** | 1.22.0 |
| backend | Five books of knowledge on death and the hereafter, and the scholars' chapters in the stations of the topics; migration 1.22.0 | **[`c020d00`](https://github.com/tajweedforall/tajweed-backend/commit/c020d005213c9ed60238e0e4dc59a11910d3cff6)** | [`0e8c5a4`](https://github.com/tajweedforall/tajweed-frontend/commit/0e8c5a4ef2d81029d63bf60015b2bb68e8d7303a) | 1.22.0 |
| web | Topics of knowledge (F54): the index, a subject and its stations; the sections in their new order; the home shows only what is ready | [`230ada5`](https://github.com/tajweedforall/tajweed-backend/commit/230ada5d369ccaa13b3ba22b798ecf624b868773) | **[`0e8c5a4`](https://github.com/tajweedforall/tajweed-frontend/commit/0e8c5a4ef2d81029d63bf60015b2bb68e8d7303a)** | 1.21.0 |
| backend | Topics of knowledge (F54): a subject as a path of ayahs, their tafsir and the chapters of the books of hadith; migration 1.21.0 | **[`230ada5`](https://github.com/tajweedforall/tajweed-backend/commit/230ada5d369ccaa13b3ba22b798ecf624b868773)** | [`6876ade`](https://github.com/tajweedforall/tajweed-frontend/commit/6876adedec7cd7ed86865c5d82039438fb4bf866) | 1.21.0 |
| web | Al-Nawawi's «التبيان في آداب حملة القرآن» on the virtues page (F29) | [`6da7d8c`](https://github.com/tajweedforall/tajweed-backend/commit/6da7d8c00190e1dd03c4c3ce88dcb3e89a8908e9) | **[`6876ade`](https://github.com/tajweedforall/tajweed-frontend/commit/6876adedec7cd7ed86865c5d82039438fb4bf866)** | 1.20.0 |
| backend | Al-Nawawi's «التبيان في آداب حملة القرآن» among the virtues (F29) | **[`6da7d8c`](https://github.com/tajweedforall/tajweed-backend/commit/6da7d8c00190e1dd03c4c3ce88dcb3e89a8908e9)** | [`5de5d9c`](https://github.com/tajweedforall/tajweed-frontend/commit/5de5d9c58ff615e675b363c8814c801b9a7bea34) | 1.20.0 |
| web | Offer al-Tabarani's Kitab al-Dua as the third book of the duas | [`1e5cf4b`](https://github.com/tajweedforall/tajweed-backend/commit/1e5cf4bd89fb464b0b3e3d3dc74b60e37b4af85e) | **[`5de5d9c`](https://github.com/tajweedforall/tajweed-frontend/commit/5de5d9c58ff615e675b363c8814c801b9a7bea34)** | 1.20.0 |
| backend | Import al-Tabarani's Kitab al-Dua, the third book of the duas | **[`1e5cf4b`](https://github.com/tajweedforall/tajweed-backend/commit/1e5cf4bd89fb464b0b3e3d3dc74b60e37b4af85e)** | [`18697fc`](https://github.com/tajweedforall/tajweed-frontend/commit/18697fc5686f270384e8f4272f9245ddd66f7231) | 1.20.0 |
| backend | Wabil Sayyib corrected in the review: 41 more slips, and the sentences cut by a page's end joined | **[`e4dbcab`](https://github.com/tajweedforall/tajweed-backend/commit/e4dbcabe8177ec9d06b594734b1725c410428fba)** | [`18697fc`](https://github.com/tajweedforall/tajweed-frontend/commit/18697fc5686f270384e8f4272f9245ddd66f7231) | 1.20.0 |
| web | Offer Wabil Sayyib as the sixth book of adhkar | [`ce94258`](https://github.com/tajweedforall/tajweed-backend/commit/ce942589ef00695a3eee68fe8be3ec1fc9278f45) | **[`18697fc`](https://github.com/tajweedforall/tajweed-frontend/commit/18697fc5686f270384e8f4272f9245ddd66f7231)** | 1.20.0 |
| backend | Import Wabil Sayyib with its unnumbered chapters and search | **[`ce94258`](https://github.com/tajweedforall/tajweed-backend/commit/ce942589ef00695a3eee68fe8be3ec1fc9278f45)** | [`42a7c53`](https://github.com/tajweedforall/tajweed-frontend/commit/42a7c539b5b90bb00dfe0b82ee860b039bd9e6a2) | 1.20.0 |

### 2026-12-28

| In | Change | Backend | Web | Database |
| --- | --- | --- | --- | --- |
| web | Frame the two opening leaves in the chosen colours and wait for QCF before showing glyphs | [`f56f7f6`](https://github.com/tajweedforall/tajweed-backend/commit/f56f7f62ba38836150fbbf8b7e6974aefb6bf8e7) | **[`42a7c53`](https://github.com/tajweedforall/tajweed-frontend/commit/42a7c539b5b90bb00dfe0b82ee860b039bd9e6a2)** | 1.20.0 |
| backend | A book added is seen at once: the lists that change without a migration are asked about each time | **[`f56f7f6`](https://github.com/tajweedforall/tajweed-backend/commit/f56f7f62ba38836150fbbf8b7e6974aefb6bf8e7)** | [`6ff3f7a`](https://github.com/tajweedforall/tajweed-frontend/commit/6ff3f7a8f6c9d369a3af430611503fc33d0fc297) | 1.20.0 |
| web | The last ayah heard stays tinted and reachable, and the list of books is always asked about | [`807e826`](https://github.com/tajweedforall/tajweed-backend/commit/807e82623b31c5e4fc4955664dc8d70d117c0e78) | **[`6ff3f7a`](https://github.com/tajweedforall/tajweed-frontend/commit/6ff3f7a8f6c9d369a3af430611503fc33d0fc297)** | 1.20.0 |
| web | From an ayah: it alone, a range, the end of its surah or the end of the mushaf | [`807e826`](https://github.com/tajweedforall/tajweed-backend/commit/807e82623b31c5e4fc4955664dc8d70d117c0e78) | **[`79e0746`](https://github.com/tajweedforall/tajweed-frontend/commit/79e07464deb5ad13e2be45947f000e776cee271e)** | 1.20.0 |
| backend | Ibn al-Sunni's «عمل اليوم والليلة» among the adhkar | **[`807e826`](https://github.com/tajweedforall/tajweed-backend/commit/807e82623b31c5e4fc4955664dc8d70d117c0e78)** | [`d0907e9`](https://github.com/tajweedforall/tajweed-frontend/commit/d0907e948bfa6a8e8c38a15f9d93497dc61c23bc) | 1.20.0 |
| web | Ibn al-Sunni's «عمل اليوم والليلة» is the fifth book of the adhkar | [`83fe8cf`](https://github.com/tajweedforall/tajweed-backend/commit/83fe8cf44e1aafd3fe02767f1118164348e327b3) | **[`d0907e9`](https://github.com/tajweedforall/tajweed-frontend/commit/d0907e948bfa6a8e8c38a15f9d93497dc61c23bc)** | 1.20.0 |
| web | The reciters by name in alphabetical order, their recitations in a window; the reciter chosen from an ayah | [`83fe8cf`](https://github.com/tajweedforall/tajweed-backend/commit/83fe8cf44e1aafd3fe02767f1118164348e327b3) | **[`21edcc7`](https://github.com/tajweedforall/tajweed-frontend/commit/21edcc72e4764493a1134523665603816041395e)** | 1.20.0 |

### 2026-12-27

| In | Change | Backend | Web | Database |
| --- | --- | --- | --- | --- |
| web | al-Nasa'i's Amal al-Yawm wal-Laylah among the adhkar (F12): the fourth book, chosen alone or with the others | [`83fe8cf`](https://github.com/tajweedforall/tajweed-backend/commit/83fe8cf44e1aafd3fe02767f1118164348e327b3) | **[`f7eebcb`](https://github.com/tajweedforall/tajweed-frontend/commit/f7eebcbe059c12b12a571115a95915decbaa6566)** | 1.20.0 |
| backend | al-Nasa'i's Amal al-Yawm wal-Laylah among the adhkar (F12), read from the private folder; one text may stand under two numbers | **[`83fe8cf`](https://github.com/tajweedforall/tajweed-backend/commit/83fe8cf44e1aafd3fe02767f1118164348e327b3)** | [`80ce3e4`](https://github.com/tajweedforall/tajweed-frontend/commit/80ce3e4535d842794d30a7d2a9aeafab753f93c7) | 1.20.0 |
| backend | Correct the quotation marks whose partner was missing, where another copy shows the place | **[`be9029b`](https://github.com/tajweedforall/tajweed-backend/commit/be9029ba17ac0dc5f8e6ea206fb72defa5706f61)** | [`80ce3e4`](https://github.com/tajweedforall/tajweed-frontend/commit/80ce3e4535d842794d30a7d2a9aeafab753f93c7) | 1.20.0 |
| backend | Correct the stray quotation marks of three private books | **[`047dee0`](https://github.com/tajweedforall/tajweed-backend/commit/047dee0c640f7d5e3ca75c3cb80e25b1bc296204)** | [`80ce3e4`](https://github.com/tajweedforall/tajweed-frontend/commit/80ce3e4535d842794d30a7d2a9aeafab753f93c7) | 1.20.0 |
| web | al-Nasa'i's Fada'il al-Quran on the virtues page (F29); the texts found in several books are one list, each with its author | [`37b4d0b`](https://github.com/tajweedforall/tajweed-backend/commit/37b4d0b5abe7796d9c4b0ac7ed9e72c1e9c61b07) | **[`80ce3e4`](https://github.com/tajweedforall/tajweed-frontend/commit/80ce3e4535d842794d30a7d2a9aeafab753f93c7)** | 1.20.0 |
| backend | al-Nasa'i's Fada'il al-Quran among the virtues (F29), read from the private folder; a book may begin at a number other than 1 | **[`37b4d0b`](https://github.com/tajweedforall/tajweed-backend/commit/37b4d0b5abe7796d9c4b0ac7ed9e72c1e9c61b07)** | [`edc586f`](https://github.com/tajweedforall/tajweed-frontend/commit/edc586f3afd17c4bc83639f37f029bc5211707ff) | 1.20.0 |
| backend | Ibn Taymiyyah's al-Kalim al-Tayyib among the adhkar and al-Bayhaqi's al-Daawat al-Kabir among the duas, read from the private folder | **[`d75ede7`](https://github.com/tajweedforall/tajweed-backend/commit/d75ede70fb613276ff167c80c2183f383c962cd2)** | [`edc586f`](https://github.com/tajweedforall/tajweed-frontend/commit/edc586f3afd17c4bc83639f37f029bc5211707ff) | 1.20.0 |
| web | Duas and adhkar in more books: al-Bayhaqi's al-Daawat al-Kabir and Ibn Taymiyyah's al-Kalim al-Tayyib, chosen one or all and searched in their texts | [`5d67fbf`](https://github.com/tajweedforall/tajweed-backend/commit/5d67fbf55449ce441ca714be9e30904f41bf537e) | **[`edc586f`](https://github.com/tajweedforall/tajweed-frontend/commit/edc586f3afd17c4bc83639f37f029bc5211707ff)** | 1.20.0 |
| web | The server sends every page with its content, the browser asks for nothing again, and an early search is kept | [`5d67fbf`](https://github.com/tajweedforall/tajweed-backend/commit/5d67fbf55449ce441ca714be9e30904f41bf537e) | **[`fe501f8`](https://github.com/tajweedforall/tajweed-frontend/commit/fe501f82c2c1fbf3a49d32886089b110a8b44a8d)** | 1.20.0 |
| backend | 1.20.0: al-Tibb al-Nabawi and Ibn Kathir's Fada'il al-Quran, a search in the books of one kind, the encyclopedia searched in several categories | **[`5d67fbf`](https://github.com/tajweedforall/tajweed-backend/commit/5d67fbf55449ce441ca714be9e30904f41bf537e)** | [`464e3dc`](https://github.com/tajweedforall/tajweed-frontend/commit/464e3dc4766b23419e11ecc00e89606370c7e35e) | 1.20.0 |
| web | Ruqyah and virtues in more books: al-Tibb al-Nabawi and Ibn Kathir's Fada'il al-Quran, chosen one or all and searched in their texts | [`33b7333`](https://github.com/tajweedforall/tajweed-backend/commit/33b73333f5b6497b629b383a0192794fcc8f9578) | **[`464e3dc`](https://github.com/tajweedforall/tajweed-frontend/commit/464e3dc4766b23419e11ecc00e89606370c7e35e)** | 1.19.0 |
| web | Hadith: the Muwatta and al-Darimi, read and searched with their edition and licence | [`33b7333`](https://github.com/tajweedforall/tajweed-backend/commit/33b73333f5b6497b629b383a0192794fcc8f9578) | **[`d2f4982`](https://github.com/tajweedforall/tajweed-frontend/commit/d2f49828e4b62f9a260a0886268abc52fbca5089)** | 1.19.0 |
| backend | Hadith: Malik's Muwatta and al-Darimi beside sunnah.com's collections, from the private folder (1.19.0) | **[`33b7333`](https://github.com/tajweedforall/tajweed-backend/commit/33b73333f5b6497b629b383a0192794fcc8f9578)** | [`99bc05d`](https://github.com/tajweedforall/tajweed-frontend/commit/99bc05df0d586d6bfe100b7b682edd57464d2ba4) | 1.19.0 |
| web | The adhkar in two books, one or both, with a search in their texts | [`6ae4ea6`](https://github.com/tajweedforall/tajweed-backend/commit/6ae4ea661ee7800041d72c830a691a1bb59dbaa3) | **[`99bc05d`](https://github.com/tajweedforall/tajweed-frontend/commit/99bc05df0d586d6bfe100b7b682edd57464d2ba4)** | 1.18.0 |
| backend | The adhkar in a second book: al-Nawawi's al-Adhkar, its parts, and a search in the texts of both (1.18.0) | **[`6ae4ea6`](https://github.com/tajweedforall/tajweed-backend/commit/6ae4ea661ee7800041d72c830a691a1bb59dbaa3)** | [`2c49eaa`](https://github.com/tajweedforall/tajweed-frontend/commit/2c49eaa88f65041d7036ea879cadaa3e124791b9) | 1.18.0 |
| web | The Names of Allah in two more books, one or all together; Enter in the index search no longer cancels its page | [`15a99c7`](https://github.com/tajweedforall/tajweed-backend/commit/15a99c7f83cdc405c6c1d5aff5e50ab536100767) | **[`2c49eaa`](https://github.com/tajweedforall/tajweed-frontend/commit/2c49eaa88f65041d7036ea879cadaa3e124791b9)** | 1.17.0 |
| backend | Read the Names of Allah in two more books from a private folder (F39, 1.17.0) | **[`15a99c7`](https://github.com/tajweedforall/tajweed-backend/commit/15a99c7f83cdc405c6c1d5aff5e50ab536100767)** | [`559753c`](https://github.com/tajweedforall/tajweed-frontend/commit/559753cc93b4c9d8f868ab450c06fd0552295b2c) | 1.17.0 |
| backend | Start the Quran Foundation syncs again when the list of translations changed | **[`50a0e7d`](https://github.com/tajweedforall/tajweed-backend/commit/50a0e7dae3bcb89b90c260fe31daef114d5f0fba)** | [`559753c`](https://github.com/tajweedforall/tajweed-frontend/commit/559753cc93b4c9d8f868ab450c06fd0552295b2c) | 1.16.0 |

### 2026-12-26

| In | Change | Backend | Web | Database |
| --- | --- | --- | --- | --- |
| backend | Complete the six books of hadith and search every hadith (1.16.0) | **[`25f1b79`](https://github.com/tajweedforall/tajweed-backend/commit/25f1b791f978a2ad8e4102d9525ef8eda8b359c4)** | [`559753c`](https://github.com/tajweedforall/tajweed-frontend/commit/559753cc93b4c9d8f868ab450c06fd0552295b2c) | 1.16.0 |
| web | One hadith page with a search everywhere, the reciter of the memorisation, the Names in three books | [`f109880`](https://github.com/tajweedforall/tajweed-backend/commit/f109880d6f747d1a41bb245b451b4cca0113051a) | **[`559753c`](https://github.com/tajweedforall/tajweed-frontend/commit/559753cc93b4c9d8f868ab450c06fd0552295b2c)** | 1.15.1 |
| web | The Names of Allah: the 99 Names with a search, their explanation and the rest of the book, in 22 languages (F39) | [`f109880`](https://github.com/tajweedforall/tajweed-backend/commit/f109880d6f747d1a41bb245b451b4cca0113051a) | **[`03c6869`](https://github.com/tajweedforall/tajweed-frontend/commit/03c6869c2e96d3dadb1b4a23497de2bd134d046f)** | 1.15.1 |
| backend | The Names of Allah: the book of al-Qahtani whole, with its 99 Names (F39, 1.15.0 and 1.15.1) | **[`f109880`](https://github.com/tajweedforall/tajweed-backend/commit/f109880d6f747d1a41bb245b451b4cca0113051a)** | [`5109590`](https://github.com/tajweedforall/tajweed-frontend/commit/5109590e0beded89268d7e03364e435cc84a301a) | 1.15.1 |
| web | Give each page the server renders its own store of answers | [`b2464e3`](https://github.com/tajweedforall/tajweed-backend/commit/b2464e38a64481cb2bb0480e2c4eef377fe1ebe5) | **[`5109590`](https://github.com/tajweedforall/tajweed-frontend/commit/5109590e0beded89268d7e03364e435cc84a301a)** | 1.14.3 |
| backend | Correct five vowel slips of the ruqyah and nine messages in seven languages (1.14.3) | **[`b2464e3`](https://github.com/tajweedforall/tajweed-backend/commit/b2464e38a64481cb2bb0480e2c4eef377fe1ebe5)** | [`2650a00`](https://github.com/tajweedforall/tajweed-frontend/commit/2650a007ae861dd4d0540c7e7fb144b6c6d02e22) | 1.14.3 |
| web | Correct 132 interface texts in 18 languages, and add the production image | [`669ba14`](https://github.com/tajweedforall/tajweed-backend/commit/669ba141fdf377519077b247d55614475692a0d8) | **[`2650a00`](https://github.com/tajweedforall/tajweed-frontend/commit/2650a007ae861dd4d0540c7e7fb144b6c6d02e22)** | 1.14.2 |
| backend | Correct dua 127 and slips of the vowel marks in the duas and the ruqyah (1.14.2) | **[`669ba14`](https://github.com/tajweedforall/tajweed-backend/commit/669ba141fdf377519077b247d55614475692a0d8)** | [`adece82`](https://github.com/tajweedforall/tajweed-frontend/commit/adece82c885288f8b2a580d6408858f99952802e) | 1.14.2 |
| backend | Say that a recording stopped arriving on Linux too, where the reader's stream is closed | **[`9b015c9`](https://github.com/tajweedforall/tajweed-backend/commit/9b015c92a100c024d3985aab56ae75754d79a055)** | [`adece82`](https://github.com/tajweedforall/tajweed-frontend/commit/adece82c885288f8b2a580d6408858f99952802e) | 1.14.1 |
| web | The duas and the ruqyah: chapters, search, from the Quran or the Sunnah, listening and a counter (F23, F38) | [`f995ac2`](https://github.com/tajweedforall/tajweed-backend/commit/f995ac265c2db499c3de29893b292be947dfe49e) | **[`adece82`](https://github.com/tajweedforall/tajweed-frontend/commit/adece82c885288f8b2a580d6408858f99952802e)** | 1.14.1 |
| backend | The duas and the ruqyah of al-Qahtani, as printed (F23, F38, 1.14.0) | **[`f995ac2`](https://github.com/tajweedforall/tajweed-backend/commit/f995ac265c2db499c3de29893b292be947dfe49e)** | [`be2eec2`](https://github.com/tajweedforall/tajweed-frontend/commit/be2eec26316b6589ab9e6aa7320321c2a789e0e9) | 1.14.1 |
| web | How the application works, in drawings and numbers, and small pictures in the user guide | [`e0d1aae`](https://github.com/tajweedforall/tajweed-backend/commit/e0d1aae19d5f52540c2bb6014da3a39740d92de9) | **[`be2eec2`](https://github.com/tajweedforall/tajweed-frontend/commit/be2eec26316b6589ab9e6aa7320321c2a789e0e9)** | 1.13.0 |
| web | Prayer methods of the Emirates, Qatar, Oman, Tunisia and Indonesia, read from their official timetables | [`e0d1aae`](https://github.com/tajweedforall/tajweed-backend/commit/e0d1aae19d5f52540c2bb6014da3a39740d92de9) | **[`41136e0`](https://github.com/tajweedforall/tajweed-frontend/commit/41136e0e7300fc544c2d05a68cd4fad558834081)** | 1.13.0 |
| web | End-to-end tests on GitHub with every push, and both books of meanings open by default | [`e0d1aae`](https://github.com/tajweedforall/tajweed-backend/commit/e0d1aae19d5f52540c2bb6014da3a39740d92de9) | **[`93040b8`](https://github.com/tajweedforall/tajweed-frontend/commit/93040b850e9bdb07e6e660e974e05703743f6f59)** | 1.13.0 |
| web | The meanings of an ayah's words (F34) and the user guide in 22 languages (F53) | [`e0d1aae`](https://github.com/tajweedforall/tajweed-backend/commit/e0d1aae19d5f52540c2bb6014da3a39740d92de9) | **[`8f3e10a`](https://github.com/tajweedforall/tajweed-frontend/commit/8f3e10a40adaf0643c79386fbe61c48173d1253b)** | 1.13.0 |
| backend | The meanings of an ayah's difficult words, from QuranEnc and Ibn Qutayba (F34, 1.13.0) | **[`e0d1aae`](https://github.com/tajweedforall/tajweed-backend/commit/e0d1aae19d5f52540c2bb6014da3a39740d92de9)** | [`daf0832`](https://github.com/tajweedforall/tajweed-frontend/commit/daf0832ae25fa00d0dfc0d39baeb14993b669f3c) | 1.13.0 |
| web | A word of an ayah opens its root in the dictionary, and an entry shows its ayahs | [`b56ddb4`](https://github.com/tajweedforall/tajweed-backend/commit/b56ddb4e152e7e6581e562ce9664c24e6e75397d) | **[`daf0832`](https://github.com/tajweedforall/tajweed-frontend/commit/daf0832ae25fa00d0dfc0d39baeb14993b669f3c)** | 1.12.0 |
| backend | From a word of an ayah to its root in the dictionary, and back (1.12.0) | **[`b56ddb4`](https://github.com/tajweedforall/tajweed-backend/commit/b56ddb4e152e7e6581e562ce9664c24e6e75397d)** | [`b0ecf0d`](https://github.com/tajweedforall/tajweed-frontend/commit/b0ecf0dc04b59f6e91e0a82de2a3484035da1be6) | 1.12.0 |
| web | Docs: the dictionary's 53 books and its paragraphs | [`fb772e9`](https://github.com/tajweedforall/tajweed-backend/commit/fb772e9285688aaaa0a741ae2fe18a3bcc2f916e) | **[`b0ecf0d`](https://github.com/tajweedforall/tajweed-frontend/commit/b0ecf0dc04b59f6e91e0a82de2a3484035da1be6)** | 1.11.0 |
| web | Dictionary: kinds and a choice of books, long entries in paragraphs with even edges | [`fb772e9`](https://github.com/tajweedforall/tajweed-backend/commit/fb772e9285688aaaa0a741ae2fe18a3bcc2f916e) | **[`3c06a3a`](https://github.com/tajweedforall/tajweed-frontend/commit/3c06a3a5fbcc60a2aa5db9cc6256a78f70a694dd)** | 1.11.0 |
| backend | Dictionary: all 53 books in five kinds, a faster search (1.11.0); the waves read several files at once | **[`fb772e9`](https://github.com/tajweedforall/tajweed-backend/commit/fb772e9285688aaaa0a741ae2fe18a3bcc2f916e)** | [`01da7a4`](https://github.com/tajweedforall/tajweed-frontend/commit/01da7a4e3b5ea0741b64d49af6d6d78e5be53f18) | 1.11.0 |

### 2026-12-25

| In | Change | Backend | Web | Database |
| --- | --- | --- | --- | --- |
| web | Write the dictionary's editions in the interface's digits and its credit in order | [`a10b799`](https://github.com/tajweedforall/tajweed-backend/commit/a10b7999fb25d9ebf7ca52d9c1fda68beeb7bf22) | **[`01da7a4`](https://github.com/tajweedforall/tajweed-frontend/commit/01da7a4e3b5ea0741b64d49af6d6d78e5be53f18)** | 1.10.0 |
| backend | Put the root a word comes from first in the dictionary's results; run the backend without an IDE | **[`a10b799`](https://github.com/tajweedforall/tajweed-backend/commit/a10b7999fb25d9ebf7ca52d9c1fda68beeb7bf22)** | [`f68032f`](https://github.com/tajweedforall/tajweed-frontend/commit/f68032f8a9696a9f3d5f299615c11b9dec145040) | 1.10.0 |
| backend | Let no browser keep a dictionary answer until every book is loaded | **[`36ed713`](https://github.com/tajweedforall/tajweed-backend/commit/36ed713f6ee41b6bfb3c8203b9302f0fad2e5af5)** | [`f68032f`](https://github.com/tajweedforall/tajweed-frontend/commit/f68032f8a9696a9f3d5f299615c11b9dec145040) | 1.10.0 |
| web | Ask for the dictionary's books again after a minute: they may arrive while the application is open | [`e479234`](https://github.com/tajweedforall/tajweed-backend/commit/e4792344221ca9ccf8c46e10579cce55eef1fc37) | **[`f68032f`](https://github.com/tajweedforall/tajweed-frontend/commit/f68032f8a9696a9f3d5f299615c11b9dec145040)** | 1.10.0 |
| web | Add the Arabic dictionary (F52): search, entries and browsing by root in 22 languages; keep the seek bar's and the index's texts in their source | [`e479234`](https://github.com/tajweedforall/tajweed-backend/commit/e4792344221ca9ccf8c46e10579cce55eef1fc37) | **[`c0ab3d8`](https://github.com/tajweedforall/tajweed-frontend/commit/c0ab3d828bf46d1cd1d136ddc4c9d5ba1434c68b)** | 1.10.0 |
| backend | Add the Arabic dictionary (F52): eight books searched by root, title, word or sentence | **[`e479234`](https://github.com/tajweedforall/tajweed-backend/commit/e4792344221ca9ccf8c46e10579cce55eef1fc37)** | [`1c255cc`](https://github.com/tajweedforall/tajweed-frontend/commit/1c255cca5aadb3f9bd5c9c668a251ca541fedcba) | 1.10.0 |
| backend | Add scripts that copy the local database out of Docker and put it back | **[`c216dc0`](https://github.com/tajweedforall/tajweed-backend/commit/c216dc070f7c7aba6f9b59281567766d777c3a18)** | [`1c255cc`](https://github.com/tajweedforall/tajweed-frontend/commit/1c255cca5aadb3f9bd5c9c668a251ca541fedcba) | 1.9.0 |
| web | Keep the printed page one size, open the ayah being recited, search the whole index | [`c73a7c2`](https://github.com/tajweedforall/tajweed-backend/commit/c73a7c22ee51ce8a5a6db753d6bf58e58fbf3be7) | **[`1c255cc`](https://github.com/tajweedforall/tajweed-frontend/commit/1c255cca5aadb3f9bd5c9c668a251ca541fedcba)** | 1.9.0 |
| web | Add the seek bar: the recording's loudness cut by the ayahs | [`c73a7c2`](https://github.com/tajweedforall/tajweed-backend/commit/c73a7c22ee51ce8a5a6db753d6bf58e58fbf3be7) | **[`35cf0d6`](https://github.com/tajweedforall/tajweed-frontend/commit/35cf0d65054be72391e04824b5be22e6bd5e80e7)** | 1.9.0 |
| backend | Add the seek bar's loudness: one surah file read once through ffmpeg (1.9.0) | **[`c73a7c2`](https://github.com/tajweedforall/tajweed-backend/commit/c73a7c22ee51ce8a5a6db753d6bf58e58fbf3be7)** | [`69d671b`](https://github.com/tajweedforall/tajweed-frontend/commit/69d671ba59bf427be1726b4782ce1d3de9c2e84c) | 1.9.0 |
| web | Apply Design 7 to the remaining pages (10C), name the days and months Chrome lacks, leave out empty hadith chapters | [`615c5ac`](https://github.com/tajweedforall/tajweed-backend/commit/615c5ac6e8769b6199d2bec9d1d5b00868960667) | **[`69d671b`](https://github.com/tajweedforall/tajweed-frontend/commit/69d671ba59bf427be1726b4782ce1d3de9c2e84c)** | 1.8.0 |
| web | Keep the Hijri calendar where the browser lacks the language, name north on the compass, leave out empty chapters | [`615c5ac`](https://github.com/tajweedforall/tajweed-backend/commit/615c5ac6e8769b6199d2bec9d1d5b00868960667) | **[`1148238`](https://github.com/tajweedforall/tajweed-frontend/commit/1148238eb63e4a756ba03193fe9490ac63c9e10a)** | 1.8.0 |
| web | Apply Design 7 to prayer, Qibla, calendars, tracker and mosques (10B) | [`615c5ac`](https://github.com/tajweedforall/tajweed-backend/commit/615c5ac6e8769b6199d2bec9d1d5b00868960667) | **[`f30bc43`](https://github.com/tajweedforall/tajweed-frontend/commit/f30bc439b0498bbd633af3168d6c27d021c7e82a)** | 1.8.0 |
| web | Write every number of the Arabic interface with the digits of the mushaf | [`615c5ac`](https://github.com/tajweedforall/tajweed-backend/commit/615c5ac6e8769b6199d2bec9d1d5b00868960667) | **[`4c68d78`](https://github.com/tajweedforall/tajweed-frontend/commit/4c68d78ea1449b23c7730b560f56250034f9eaa6)** | 1.8.0 |
| web | Line up the reciters' names at the top of each row | [`615c5ac`](https://github.com/tajweedforall/tajweed-backend/commit/615c5ac6e8769b6199d2bec9d1d5b00868960667) | **[`b533594`](https://github.com/tajweedforall/tajweed-frontend/commit/b533594b509ecb1047ce21ef7762174241835c5e)** | 1.8.0 |
| web | Apply Design 7 to the Quran, listening and study screens (10A) | [`615c5ac`](https://github.com/tajweedforall/tajweed-backend/commit/615c5ac6e8769b6199d2bec9d1d5b00868960667) | **[`4a1bc3d`](https://github.com/tajweedforall/tajweed-frontend/commit/4a1bc3dedb6ea6be23909e695a1c757a06064d77)** | 1.8.0 |
| web | Let a surah opened at an ayah scroll freely and open the tafsirs from the design page | [`615c5ac`](https://github.com/tajweedforall/tajweed-backend/commit/615c5ac6e8769b6199d2bec9d1d5b00868960667) | **[`74eae8a`](https://github.com/tajweedforall/tajweed-frontend/commit/74eae8a8db92df6e0d13fe258fcb3a9355eb5a5e)** | 1.8.0 |
| web | Keep focused direction chips in view and verify settings and reference navigation | [`615c5ac`](https://github.com/tajweedforall/tajweed-backend/commit/615c5ac6e8769b6199d2bec9d1d5b00868960667) | **[`404ceca`](https://github.com/tajweedforall/tajweed-frontend/commit/404ceca38be01052b89851c3ac10d66b3fa545eb)** | 1.8.0 |
| web | Use the shared paintings on first launch and in the juz list and retire the legacy landscapes | [`615c5ac`](https://github.com/tajweedforall/tajweed-backend/commit/615c5ac6e8769b6199d2bec9d1d5b00868960667) | **[`3acc515`](https://github.com/tajweedforall/tajweed-frontend/commit/3acc515c9f989fd6c333a436bcfc766f27b49b23)** | 1.8.0 |

### 2026-12-24

| In | Change | Backend | Web | Database |
| --- | --- | --- | --- | --- |
| web | Explain all 29 directions with interactive colour points and verified source links | [`615c5ac`](https://github.com/tajweedforall/tajweed-backend/commit/615c5ac6e8769b6199d2bec9d1d5b00868960667) | **[`9963a47`](https://github.com/tajweedforall/tajweed-frontend/commit/9963a47dbf9fedb073127febe9bc0c5eb4f16891)** | 1.8.0 |
| web | Bring the shared day and night controls and watercolour cards to Settings | [`615c5ac`](https://github.com/tajweedforall/tajweed-backend/commit/615c5ac6e8769b6199d2bec9d1d5b00868960667) | **[`f210c17`](https://github.com/tajweedforall/tajweed-frontend/commit/f210c17ee2378e7e1b2eccdb7259e3a1792f3199)** | 1.8.0 |
| web | Show one time for the next prayer after Isha and keep the day period on its own side | [`615c5ac`](https://github.com/tajweedforall/tajweed-backend/commit/615c5ac6e8769b6199d2bec9d1d5b00868960667) | **[`a212764`](https://github.com/tajweedforall/tajweed-frontend/commit/a212764dbe5e09437269a2e5f316a38f078347bd)** | 1.8.0 |
| backend | Accept the web on 4201 again beside 4200 and 24201 | **[`615c5ac`](https://github.com/tajweedforall/tajweed-backend/commit/615c5ac6e8769b6199d2bec9d1d5b00868960667)** | [`e33bf81`](https://github.com/tajweedforall/tajweed-frontend/commit/e33bf8153676c998064a71c2d86cf5d6e11d013e) | 1.8.0 |
| web | Verify the design 7 paths and improve narrow labels and night contrast | [`fb767d8`](https://github.com/tajweedforall/tajweed-backend/commit/fb767d88109dde3209c7307f64c13052120c6278) | **[`e33bf81`](https://github.com/tajweedforall/tajweed-frontend/commit/e33bf8153676c998064a71c2d86cf5d6e11d013e)** | 1.8.0 |
| web | Show the full catalogue as quiet rows with availability under each name | [`fb767d8`](https://github.com/tajweedforall/tajweed-backend/commit/fb767d88109dde3209c7307f64c13052120c6278) | **[`ad93dc7`](https://github.com/tajweedforall/tajweed-frontend/commit/ad93dc7a00d86e6ddfe80d35f3bcff1ea41dad4d)** | 1.8.0 |
| web | Bring the design 7 home and prayer page onto one local timetable | [`fb767d8`](https://github.com/tajweedforall/tajweed-backend/commit/fb767d88109dde3209c7307f64c13052120c6278) | **[`e66bd19`](https://github.com/tajweedforall/tajweed-frontend/commit/e66bd19dcbde66a89dc58f83b22ad855df4c457a)** | 1.8.0 |
| web | Give the shared layout four responsive links, a local clock and space for playback | [`fb767d8`](https://github.com/tajweedforall/tajweed-backend/commit/fb767d88109dde3209c7307f64c13052120c6278) | **[`ab0cef4`](https://github.com/tajweedforall/tajweed-frontend/commit/ab0cef42bd3db34da9e83e116b09ba1cae97c0ea)** | 1.8.0 |
| web | Emit the home module with line breaks and render responsive watercolours | [`fb767d8`](https://github.com/tajweedforall/tajweed-backend/commit/fb767d88109dde3209c7307f64c13052120c6278) | **[`8524229`](https://github.com/tajweedforall/tajweed-frontend/commit/8524229791e678724378f18f12396e537a22275b)** | 1.8.0 |
| web | Separate the flat home destinations from the nine ready-first section groups | [`fb767d8`](https://github.com/tajweedforall/tajweed-backend/commit/fb767d88109dde3209c7307f64c13052120c6278) | **[`03239d7`](https://github.com/tajweedforall/tajweed-frontend/commit/03239d72f1cc0a914e39a95487551d10e8bd1217)** | 1.8.0 |
| web | Sync design 7 themes, translations, icons and responsive paintings | [`fb767d8`](https://github.com/tajweedforall/tajweed-backend/commit/fb767d88109dde3209c7307f64c13052120c6278) | **[`7b5262b`](https://github.com/tajweedforall/tajweed-frontend/commit/7b5262b95e188c49c92ee98c9598fc476a86a882)** | 1.8.0 |
| web | The end-to-end tests look for the local site on port 24201 (Windows reserved 4201 - 4300) | [`fb767d8`](https://github.com/tajweedforall/tajweed-backend/commit/fb767d88109dde3209c7307f64c13052120c6278) | **[`1dcc431`](https://github.com/tajweedforall/tajweed-frontend/commit/1dcc431c23d39e93cec2c7f120342d0eccc94fd4)** | 1.8.0 |
| backend | Accept the web's new local port 24201 (Windows reserved 4201 - 4300) | **[`fb767d8`](https://github.com/tajweedforall/tajweed-backend/commit/fb767d88109dde3209c7307f64c13052120c6278)** | [`3c39f1e`](https://github.com/tajweedforall/tajweed-frontend/commit/3c39f1e28eac22494cebda6ddf9bf4bec776303e) | 1.8.0 |

### 2026-12-22

| In | Change | Backend | Web | Database |
| --- | --- | --- | --- | --- |
| backend | Quran Foundation syncs: start again from a bootstrap when the stored token is refused | **[`37fda6e`](https://github.com/tajweedforall/tajweed-backend/commit/37fda6e911d480e9800f71f6826978f1b392fbef)** | [`3c39f1e`](https://github.com/tajweedforall/tajweed-frontend/commit/3c39f1e28eac22494cebda6ddf9bf4bec776303e) | 1.8.0 |

### 2026-12-18

| In | Change | Backend | Web | Database |
| --- | --- | --- | --- | --- |
| web | Translations from QuranEnc and the Quran Foundation as tabs, footnotes folded | [`0539e86`](https://github.com/tajweedforall/tajweed-backend/commit/0539e86d02b162cbaf4017c418afaa3ef3eae66c) | **[`3c39f1e`](https://github.com/tajweedforall/tajweed-frontend/commit/3c39f1e28eac22494cebda6ddf9bf4bec776303e)** | 1.8.0 |
| backend | Translations from QuranEnc and the Quran Foundation, each with its source | **[`0539e86`](https://github.com/tajweedforall/tajweed-backend/commit/0539e86d02b162cbaf4017c418afaa3ef3eae66c)** | [`00a57ac`](https://github.com/tajweedforall/tajweed-frontend/commit/00a57ac46c29d1ad09c69b6cfcb6ced4bd3b02a9) | 1.8.0 |

### 2026-12-11

| In | Change | Backend | Web | Database |
| --- | --- | --- | --- | --- |
| web | Every button and field through the Material wrappers | [`638a907`](https://github.com/tajweedforall/tajweed-backend/commit/638a907d7b31e0158a87858ae8637b1b8157f5eb) | **[`00a57ac`](https://github.com/tajweedforall/tajweed-frontend/commit/00a57ac46c29d1ad09c69b6cfcb6ced4bd3b02a9)** | 1.7.1 |

### 2026-12-09

| In | Change | Backend | Web | Database |
| --- | --- | --- | --- | --- |
| web | Keep the tashkeel of an adhkar text that holds the Quran's words | [`638a907`](https://github.com/tajweedforall/tajweed-backend/commit/638a907d7b31e0158a87858ae8637b1b8157f5eb) | **[`1bfa512`](https://github.com/tajweedforall/tajweed-frontend/commit/1bfa512fd4851e6f1f1cc26ea40bc5eed24107f2)** | 1.7.1 |
| backend | Flag adhkar texts said in the Quran's own words so their tashkeel is kept | **[`638a907`](https://github.com/tajweedforall/tajweed-backend/commit/638a907d7b31e0158a87858ae8637b1b8157f5eb)** | [`dad1300`](https://github.com/tajweedforall/tajweed-frontend/commit/dad1300803591f41e7f12a2f8eaafd178f7faa83) | 1.7.1 |
| web | Text tools: tashkeel switch, size, copy, share, print; Material themed by design 3 | [`1a043c4`](https://github.com/tajweedforall/tajweed-backend/commit/1a043c45546fdd1ac919c67e36b675d44b0f8910) | **[`dad1300`](https://github.com/tajweedforall/tajweed-frontend/commit/dad1300803591f41e7f12a2f8eaafd178f7faa83)** | 1.7.1 |

### 2026-12-08

| In | Change | Backend | Web | Database |
| --- | --- | --- | --- | --- |
| web | Adhkar from Hisn al-Muslim (F12) and its virtues (F29) | [`1a043c4`](https://github.com/tajweedforall/tajweed-backend/commit/1a043c45546fdd1ac919c67e36b675d44b0f8910) | **[`051286d`](https://github.com/tajweedforall/tajweed-frontend/commit/051286d919eb902b3f9819f97750cdffef3ef4eb)** | 1.7.1 |
| backend | Adhkar from Hisn al-Muslim (F12) and its virtues (F29) | **[`1a043c4`](https://github.com/tajweedforall/tajweed-backend/commit/1a043c45546fdd1ac919c67e36b675d44b0f8910)** | [`ea80607`](https://github.com/tajweedforall/tajweed-frontend/commit/ea80607400d971d9d7cf86893d49e93fef56c0f5) | 1.7.1 |
| web | Sources: the sites the content comes from — Hisn al-Muslim's official site and sunnah.com first | [`f7652d9`](https://github.com/tajweedforall/tajweed-backend/commit/f7652d979c5d51122e891ca3ce04f2efbc667516) | **[`ea80607`](https://github.com/tajweedforall/tajweed-frontend/commit/ea80607400d971d9d7cf86893d49e93fef56c0f5)** | 1.6.0 |

### 2026-12-07

| In | Change | Backend | Web | Database |
| --- | --- | --- | --- | --- |
| backend | Note that IntelliJ must be restarted to see a new user environment variable | **[`f7652d9`](https://github.com/tajweedforall/tajweed-backend/commit/f7652d979c5d51122e891ca3ce04f2efbc667516)** | [`dc07bfc`](https://github.com/tajweedforall/tajweed-frontend/commit/dc07bfc38399cb536a9a7c0c1b0eab79c1c5ad30) | 1.6.0 |
| backend | SunnahComSync: the Javadoc of number() back above it | **[`a01a4cc`](https://github.com/tajweedforall/tajweed-backend/commit/a01a4cc74261b960770f8512b73999ab2b793641)** | [`dc07bfc`](https://github.com/tajweedforall/tajweed-frontend/commit/dc07bfc38399cb536a9a7c0c1b0eab79c1c5ad30) | 1.6.0 |
| backend | Reciters: the three held moshafs (rows 323 - 325); sunnah.com sync reads its yes/no flags | **[`69dc004`](https://github.com/tajweedforall/tajweed-backend/commit/69dc004d9276d47b20d468fdef11ad9c7de42aa3)** | [`dc07bfc`](https://github.com/tajweedforall/tajweed-frontend/commit/dc07bfc38399cb536a9a7c0c1b0eab79c1c5ad30) | 1.6.0 |
| backend | Hadith: sunnah.com's collections (migration 1.6.0, sync, endpoints); the incomplete mp3quran moshafs | **[`76584f1`](https://github.com/tajweedforall/tajweed-backend/commit/76584f137462cc30df9e39a4551a6d1f0aa4bbdf)** | [`dc07bfc`](https://github.com/tajweedforall/tajweed-frontend/commit/dc07bfc38399cb536a9a7c0c1b0eab79c1c5ad30) | 1.6.0 |
| web | Hadith: the collections of sunnah.com (books, hadiths in every language, grades, credit) | [`70dc020`](https://github.com/tajweedforall/tajweed-backend/commit/70dc020e220cb6dbd83b69ec0e6d7a96a37f8b48) | **[`dc07bfc`](https://github.com/tajweedforall/tajweed-frontend/commit/dc07bfc38399cb536a9a7c0c1b0eab79c1c5ad30)** | 1.5.0 |
| backend | Every other complete mp3quran moshaf added: 149 recitations, 176 reciters | **[`70dc020`](https://github.com/tajweedforall/tajweed-backend/commit/70dc020e220cb6dbd83b69ec0e6d7a96a37f8b48)** | [`da12b44`](https://github.com/tajweedforall/tajweed-frontend/commit/da12b4446fa8766763560d5bc909d54ddfb2bf28) | 1.5.0 |

### 2026-12-01

| In | Change | Backend | Web | Database |
| --- | --- | --- | --- | --- |
| web | Mushaf: the hovered ayah tinted whole across its lines; the surah name with room in its cartouche | [`96c9edc`](https://github.com/tajweedforall/tajweed-backend/commit/96c9edc3f1689ff7d0f48c95388ce9bc54c148f1) | **[`da12b44`](https://github.com/tajweedforall/tajweed-frontend/commit/da12b4446fa8766763560d5bc909d54ddfb2bf28)** | 1.5.0 |
| web | The player and the mushaf split; Playwright end-to-end tests | [`96c9edc`](https://github.com/tajweedforall/tajweed-backend/commit/96c9edc3f1689ff7d0f48c95388ce9bc54c148f1) | **[`5b231ef`](https://github.com/tajweedforall/tajweed-frontend/commit/5b231ef827ba0967d107b6beca9abb8e7a920afc)** | 1.5.0 |
| backend | Flyway squashed before the first deployment; the catalogues repeatable | **[`96c9edc`](https://github.com/tajweedforall/tajweed-backend/commit/96c9edc3f1689ff7d0f48c95388ce9bc54c148f1)** | [`01c95d7`](https://github.com/tajweedforall/tajweed-frontend/commit/01c95d77cfb0002b91a5bc9171a0f05769fbb8ff) | 1.5.0 |
| web | AGENTS.md: the juz list beside the pages | [`4fcb457`](https://github.com/tajweedforall/tajweed-backend/commit/4fcb457a24ce0ec1117a4e1a36860a165cfbb1dd) | **[`01c95d7`](https://github.com/tajweedforall/tajweed-frontend/commit/01c95d77cfb0002b91a5bc9171a0f05769fbb8ff)** | 1.11.3 |
| web | The juz list shows the surah the juz begins inside; CLI analytics off in angular.json | [`4fcb457`](https://github.com/tajweedforall/tajweed-backend/commit/4fcb457a24ce0ec1117a4e1a36860a165cfbb1dd) | **[`a31eb44`](https://github.com/tajweedforall/tajweed-frontend/commit/a31eb44fb537d77602f0abfa29ffeb689f25380e)** | 1.11.3 |
| web | The surah band reads «سورة الأعراف»; every drop-down list searchable; the reciters searchable | [`4fcb457`](https://github.com/tajweedforall/tajweed-backend/commit/4fcb457a24ce0ec1117a4e1a36860a165cfbb1dd) | **[`eccbe34`](https://github.com/tajweedforall/tajweed-frontend/commit/eccbe346824b8ac6a9e3253d95afa77273858540)** | 1.11.3 |
| backend | The 24 recommended reciters added (1.11.3) | **[`4fcb457`](https://github.com/tajweedforall/tajweed-backend/commit/4fcb457a24ce0ec1117a4e1a36860a165cfbb1dd)** | [`ed96b53`](https://github.com/tajweedforall/tajweed-frontend/commit/ed96b53e0f7d3ce42dc5074bb27710736155c530) | 1.11.3 |
| web | AGENTS.md: the home as design 3 and «كل الأقسام» | [`786c7bf`](https://github.com/tajweedforall/tajweed-backend/commit/786c7bffd972d78a02bfb68450ce330f57d2de15) | **[`ed96b53`](https://github.com/tajweedforall/tajweed-frontend/commit/ed96b53e0f7d3ce42dc5074bb27710736155c530)** | 1.11.2 |
| web | The home as design 3, «كل الأقسام», and a page for every section not ready yet | [`786c7bf`](https://github.com/tajweedforall/tajweed-backend/commit/786c7bffd972d78a02bfb68450ce330f57d2de15) | **[`9e02f6b`](https://github.com/tajweedforall/tajweed-frontend/commit/9e02f6b8aca6cd847d46047a95eee654cb22dbf2)** | 1.11.2 |
| backend | Ahmed Amer and Mustafa Ismail added (1.11.2) | **[`786c7bf`](https://github.com/tajweedforall/tajweed-backend/commit/786c7bffd972d78a02bfb68450ce330f57d2de15)** | [`7991a25`](https://github.com/tajweedforall/tajweed-frontend/commit/7991a2536546c3675221b707c39747ae2cb3e981) | 1.11.2 |
| backend | Reciters added on the author's request: 9 reciters, 13 recitations | **[`09a2cd5`](https://github.com/tajweedforall/tajweed-backend/commit/09a2cd5cb88fb8df63396ae39d7ca44dc1ea12fc)** | [`7991a25`](https://github.com/tajweedforall/tajweed-frontend/commit/7991a2536546c3675221b707c39747ae2cb3e981) | 1.11.1 |
| web | Translation of the meanings in the surah reader, with its source; home landscape removed | [`601199f`](https://github.com/tajweedforall/tajweed-backend/commit/601199f867cf06640a37b4252fd39c89f87304a7) | **[`7991a25`](https://github.com/tajweedforall/tajweed-frontend/commit/7991a2536546c3675221b707c39747ae2cb3e981)** | 1.10.0 |
| backend | Translations of the meanings with their sources; search: the small alef and Latin ee / oo | **[`601199f`](https://github.com/tajweedforall/tajweed-backend/commit/601199f867cf06640a37b4252fd39c89f87304a7)** | [`bee998e`](https://github.com/tajweedforall/tajweed-frontend/commit/bee998e6de2d20521abcc2a628fec58760e68f13) | 1.10.0 |

### 2026-11-29

| In | Change | Backend | Web | Database |
| --- | --- | --- | --- | --- |
| web | Home landscape wallpaper, virtues, blessed days, misbaha, nearby mosques, surah name meanings | [`76c63a8`](https://github.com/tajweedforall/tajweed-backend/commit/76c63a89dea0e2fa2f6b5853922b7c146efb2485) | **[`bee998e`](https://github.com/tajweedforall/tajweed-frontend/commit/bee998e6de2d20521abcc2a628fec58760e68f13)** | 1.9.0 |
| backend | Nearby mosques from OpenStreetMap, surah name meanings, hadith grades in lists | **[`76c63a8`](https://github.com/tajweedforall/tajweed-backend/commit/76c63a89dea0e2fa2f6b5853922b7c146efb2485)** | [`27bcf6f`](https://github.com/tajweedforall/tajweed-frontend/commit/27bcf6f964207c03e94ca0acaf920a54285289fb) | 1.9.0 |

### 2026-11-27

| In | Change | Backend | Web | Database |
| --- | --- | --- | --- | --- |
| web | Zakat calculator (F42): Egypt's and Saudi Arabia's rulings side by side | [`a70a483`](https://github.com/tajweedforall/tajweed-backend/commit/a70a4832bf19c408b01c4f9cb3ad5a234215494d) | **[`27bcf6f`](https://github.com/tajweedforall/tajweed-frontend/commit/27bcf6f964207c03e94ca0acaf920a54285289fb)** | 1.8.0 |
| web | Study tools, kids, settings and the privacy page | [`a70a483`](https://github.com/tajweedforall/tajweed-backend/commit/a70a4832bf19c408b01c4f9cb3ad5a234215494d) | **[`b48bb28`](https://github.com/tajweedforall/tajweed-frontend/commit/b48bb28444401e0deee7600abfb69152e58e236f)** | 1.8.0 |
| backend | The King Fahd letter shapes: qf_mushaf_word from the Quran Foundation | **[`a70a483`](https://github.com/tajweedforall/tajweed-backend/commit/a70a4832bf19c408b01c4f9cb3ad5a234215494d)** | [`c25746f`](https://github.com/tajweedforall/tajweed-frontend/commit/c25746f48be0833823363326b4fac79839d1c1e4) | 1.8.0 |
| web | The printed pages in the King Fahd letter shapes (QCF V1) | [`e32ee97`](https://github.com/tajweedforall/tajweed-backend/commit/e32ee97402627b02af33bf0d21df659877341207) | **[`c25746f`](https://github.com/tajweedforall/tajweed-frontend/commit/c25746f48be0833823363326b4fac79839d1c1e4)** | 1.7.1 |
| web | Docs: the printed look and the QCF V1 fonts to come | [`e32ee97`](https://github.com/tajweedforall/tajweed-backend/commit/e32ee97402627b02af33bf0d21df659877341207) | **[`ee3a41e`](https://github.com/tajweedforall/tajweed-frontend/commit/ee3a41ef4f3262a009f11e628d78356583da7aff)** | 1.7.1 |
| web | The printed pages: our own ornament, the printed header, marks on their words | [`e32ee97`](https://github.com/tajweedforall/tajweed-backend/commit/e32ee97402627b02af33bf0d21df659877341207) | **[`165f452`](https://github.com/tajweedforall/tajweed-frontend/commit/165f45259d4dfbf555405dc1e42522f6e3e89965)** | 1.7.1 |

### 2026-11-26

| In | Change | Backend | Web | Database |
| --- | --- | --- | --- | --- |
| web | The printed mushaf pages: two pages like an open mushaf (design 3) | [`e32ee97`](https://github.com/tajweedforall/tajweed-backend/commit/e32ee97402627b02af33bf0d21df659877341207) | **[`bb04aef`](https://github.com/tajweedforall/tajweed-frontend/commit/bb04aef40070539147c67d2dd46929fae7c0fe78)** | 1.7.1 |
| backend | /v1/pages/{page}: rubAyahIds — where the printed page draws the quarter sign | **[`e32ee97`](https://github.com/tajweedforall/tajweed-backend/commit/e32ee97402627b02af33bf0d21df659877341207)** | [`00b7527`](https://github.com/tajweedforall/tajweed-frontend/commit/00b7527e3c06f6d2c7589c933d89e5bb9be5af5d) | 1.7.1 |
| backend | The printed mushaf's lines: mushaf_line and /v1/pages/{page} lines | **[`59cc2f6`](https://github.com/tajweedforall/tajweed-backend/commit/59cc2f64914aad027bede9f0d435af8b37c5ffe4)** | [`00b7527`](https://github.com/tajweedforall/tajweed-frontend/commit/00b7527e3c06f6d2c7589c933d89e5bb9be5af5d) | 1.7.1 |
| backend | CORS: allow the web on this computer at 4200 and 4201 by default | **[`b08ebb8`](https://github.com/tajweedforall/tajweed-backend/commit/b08ebb806481ba040df4c702a993064b35186fbe)** | [`00b7527`](https://github.com/tajweedforall/tajweed-frontend/commit/00b7527e3c06f6d2c7589c933d89e5bb9be5af5d) | 1.6.0 |
| web | The web's ready features: reader, search, playback, radio, hadith, prayer | [`e401db6`](https://github.com/tajweedforall/tajweed-backend/commit/e401db637f41088a8c4c1e67f9af52c397c9c62a) | **[`00b7527`](https://github.com/tajweedforall/tajweed-frontend/commit/00b7527e3c06f6d2c7589c933d89e5bb9be5af5d)** | 1.6.0 |
| backend | compose.yaml: a fixed container name and restart unless stopped | **[`e401db6`](https://github.com/tajweedforall/tajweed-backend/commit/e401db637f41088a8c4c1e67f9af52c397c9c62a)** | [`682097f`](https://github.com/tajweedforall/tajweed-frontend/commit/682097f1441ef1ff409e724b8d4f10e34c57f320) | 1.6.0 |
| web | Scaffold the web application (P0-08): Angular 22.3 with SSR, the 22 languages in the URL, design 3 | [`c82ae1e`](https://github.com/tajweedforall/tajweed-backend/commit/c82ae1e969c96ae44cddfb6e95687216bb624b9b) | **[`682097f`](https://github.com/tajweedforall/tajweed-frontend/commit/682097f1441ef1ff409e724b8d4f10e34c57f320)** | 1.6.0 |
| web | AGENTS.md: the parent file is now ../tajweed-docs/AGENTS.md | [`c82ae1e`](https://github.com/tajweedforall/tajweed-backend/commit/c82ae1e969c96ae44cddfb6e95687216bb624b9b) | **[`f4c22a6`](https://github.com/tajweedforall/tajweed-frontend/commit/f4c22a6197bbdaa76445df44f52b6bdb188a9784)** | 1.6.0 |
| backend | AGENTS.md: the parent file is now ../tajweed-docs/AGENTS.md | **[`c82ae1e`](https://github.com/tajweedforall/tajweed-backend/commit/c82ae1e969c96ae44cddfb6e95687216bb624b9b)** | [`6a0fcee`](https://github.com/tajweedforall/tajweed-frontend/commit/6a0fcee9b5c4303a2da09218946c7e43b3ba4d5d) | 1.6.0 |
| backend | Tafsir sync: one entry per resource group in the filter; production check passed (42,623 rows) | **[`ddf8ac0`](https://github.com/tajweedforall/tajweed-backend/commit/ddf8ac0e9863de60b6501cd164991a7703236744)** | [`6a0fcee`](https://github.com/tajweedforall/tajweed-frontend/commit/6a0fcee9b5c4303a2da09218946c7e43b3ba4d5d) | 1.6.0 |
| backend | Keys guide: production access later; check the scopes first | **[`bb46b95`](https://github.com/tajweedforall/tajweed-backend/commit/bb46b9553dcfeff5b9ced18aed6095355155c764)** | [`6a0fcee`](https://github.com/tajweedforall/tajweed-frontend/commit/6a0fcee9b5c4303a2da09218946c7e43b3ba4d5d) | 1.6.0 |
| backend | Tafsir sync: skip what an environment does not offer; live check passed on pre-live | **[`549a814`](https://github.com/tajweedforall/tajweed-backend/commit/549a81466942d94812e5ee23fe1586d3769a1b02)** | [`6a0fcee`](https://github.com/tajweedforall/tajweed-frontend/commit/6a0fcee9b5c4303a2da09218946c7e43b3ba4d5d) | 1.6.0 |

### 2026-11-23

| In | Change | Backend | Web | Database |
| --- | --- | --- | --- | --- |
| backend | Radio, HadeethEnc hadiths, Quran Foundation tafsirs, recitation 38 (Hudhaify) | **[`9e2fbd3`](https://github.com/tajweedforall/tajweed-backend/commit/9e2fbd3c145ea467247d1b11dc8a4093b690abfc)** | [`6a0fcee`](https://github.com/tajweedforall/tajweed-frontend/commit/6a0fcee9b5c4303a2da09218946c7e43b3ba4d5d) | 1.6.0 |

### 2026-11-22

| In | Change | Backend | Web | Database |
| --- | --- | --- | --- | --- |
| backend | P0-14: the clients' guide to the phase 1 API and the phones' Quran bundle | **[`548e1f8`](https://github.com/tajweedforall/tajweed-backend/commit/548e1f86638616f19cae592a7a4eba9f5121359f)** | [`6a0fcee`](https://github.com/tajweedforall/tajweed-frontend/commit/6a0fcee9b5c4303a2da09218946c7e43b3ba4d5d) | 1.3.1 |
| backend | The reciter module (F3, F4, F11): catalogue, audio sources, ayah timings, health check | **[`03d4c59`](https://github.com/tajweedforall/tajweed-backend/commit/03d4c59849f1297c9095b3d28b16f9b755e66691)** | [`6a0fcee`](https://github.com/tajweedforall/tajweed-frontend/commit/6a0fcee9b5c4303a2da09218946c7e43b3ba4d5d) | 1.3.1 |

### 2026-11-21

| In | Change | Backend | Web | Database |
| --- | --- | --- | --- | --- |
| backend | Quran search (F16): the Tanzil search text and GET /v1/quran-search | **[`8bda0ca`](https://github.com/tajweedforall/tajweed-backend/commit/8bda0cab6f82e304b59477cb39757fb5c3692121)** | [`6a0fcee`](https://github.com/tajweedforall/tajweed-frontend/commit/6a0fcee9b5c4303a2da09218946c7e43b3ba4d5d) | 1.2.1 |
| backend | Phase 1: the quran module — Tanzil text imported byte for byte, served by /v1/surahs, /v1/pages, /v1/juzs | **[`f0ddae8`](https://github.com/tajweedforall/tajweed-backend/commit/f0ddae8175bbaecd16dc5b551674463f83f5022c)** | [`6a0fcee`](https://github.com/tajweedforall/tajweed-frontend/commit/6a0fcee9b5c4303a2da09218946c7e43b3ba4d5d) | 1.1.1 |
| backend | AGENTS.md: CI is green on GitHub | **[`a414e3f`](https://github.com/tajweedforall/tajweed-backend/commit/a414e3f525b788698608377fa7a057b0702bb847)** | [`6a0fcee`](https://github.com/tajweedforall/tajweed-frontend/commit/6a0fcee9b5c4303a2da09218946c7e43b3ba4d5d) | 1.0.0 |
| backend | CI: make gradlew executable (it was committed from Windows without the execute bit) | **[`9b14933`](https://github.com/tajweedforall/tajweed-backend/commit/9b1493320e8bc53ac56c11e8e38a234f0596ad14)** | [`6a0fcee`](https://github.com/tajweedforall/tajweed-frontend/commit/6a0fcee9b5c4303a2da09218946c7e43b3ba4d5d) | 1.0.0 |
| backend | Scaffold the backend (P0-07): Spring Boot 4.2, Java 25, PostgreSQL 18 | **[`047087a`](https://github.com/tajweedforall/tajweed-backend/commit/047087a6d3d34237f4c7deb25eafdd6bff0c409b)** | [`6a0fcee`](https://github.com/tajweedforall/tajweed-frontend/commit/6a0fcee9b5c4303a2da09218946c7e43b3ba4d5d) | 1.0.0 |

### 2026-11-17

| In | Change | Backend | Web | Database |
| --- | --- | --- | --- | --- |
| web | chore: create the repository with README, AGENTS.md and the MIT licence | [`2295d63`](https://github.com/tajweedforall/tajweed-backend/commit/2295d639e8b86f90059e501bff17e9c27258f48a) | **[`6a0fcee`](https://github.com/tajweedforall/tajweed-frontend/commit/6a0fcee9b5c4303a2da09218946c7e43b3ba4d5d)** | — |
| backend | chore: create the repository with README, AGENTS.md and the MIT licence | **[`2295d63`](https://github.com/tajweedforall/tajweed-backend/commit/2295d639e8b86f90059e501bff17e9c27258f48a)** | — | — |

<!-- end of changes -->
