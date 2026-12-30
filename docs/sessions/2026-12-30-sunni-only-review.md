# Sunni authors and scholars only, and no encouragement of wine: the review, 2026-12-30 (Claude)

The author: «شغلنا كله تبع الدين الإسلامي السني وليس الشيعي», «اي حد شيعي مايدخلش معانا في التطبيق», «تشجيع شرب الخمر لا مايدخلش نهائي», and: search well in many sources before a
scholar or a book is taken out, since the Shia may claim one who is not theirs. He left the review to me ([R22](../plan/decisions.md)). No table or endpoint changed. A life, or a part of a book,
is shown whole or left out whole; nothing is cut from inside a text.

## Who was looked into

The names of the 88 scholars, the authors of the dictionaries, tafsirs and other books, the 244 reciters, the radio stations and the translations. The sources first were the Sunni books
of men and the person's own books.

| Who | What was found | Decision |
| --- | --- | --- |
| نصير الدين الطوسي | Ibn Taymiyya counts him among the imams of the Rafida, and says he and his companions drank wine in Ramadan and did not pray; his own «تجريد الاعتقاد» | out |
| المسعودي | Ibn Hajar, «لسان الميزان»: his books show plainly that he was a Shia Mu'tazili, with a passage that stands in «مروج الذهب»; al-Najashi lists him. **On the other side**: al-Dhahabi calls him only a Mu'tazili, and al-Subki lists him among the Shafi'is | out |
| ابن النديم, author of «الفهرست» | al-Dhahabi: a Shia Mu'tazili; Ibn Hajar: a Rafidi Mu'tazili, who calls the Sunnis «الحشوية» | his book is out |
| الصاحب بن عباد, author of «المحيط في اللغة» | al-Dhahabi, «السير»: a Shia Mu'tazili innovator, who spoke ill of al-Bukhari; Ibn Hajar: Shia in creed. **On the other side**: his book on the imamate accepts those before Ali | his dictionary is out |
| جابر بن حيان | al-Qifti: on the way of the Sufis, like al-Muhasibi. The claim that he was a Shia comes from Ibn al-Nadim; the two old Shia lists of authors do not name him. Books with extreme Shia teaching carry his name, and scholars doubt they are his. No source was found that says in plain words that he was a Sunni | not proven: stays |
| ابن فندق البيهقي, البيروني, ابن منظور, نشوان الحميري | their own books speak against it | stay |
| ابن سينا | his father and brother were Isma'ili; he writes that he did not accept it. His creed was condemned by al-Ghazali and others; al-Dhahabi and Ibn Khallikan tell of his repentance | stays, with those two lives only |
| الفارابي, الرازي, الكندي, الجاحظ | their creed was criticised, some of them severely; nothing proves that they were Shia | stay |
| the reciter سيد أحمد هاشمي | nothing found, for or against | not settled: stays |

## What was taken out

- **Books**: «الفهرست» (10 lives), «الضوء اللامع» (one life, full of ugly accusations), the dictionary «المحيط في اللغة» (5,919 entries). A database that holds them loses them at the next start.
- **Lives**, for the persons above, or for wine, indecent verses, mockery of an ayah or a ritual to a star in them: الفارابي in three books, ابن سينا in three, الرازي in one, الكندي in one, المسعودي in three,
  الطوسي in two, أبو بكر بن زهر in three, and الجاحظ، البتاني، ابن يونس، ياقوت in «وفيات الأعيان».
- **Eight of the 71 parts of «نزهة المشتاق»**, for explicit words: climate 1, parts 3 and 8 · climate 2, parts 8 and 9 · climate 3, parts 1 and 5 · climate 5, part 9 · climate 6, part 6. Six maps went with
  them. ⚠ Climate 3, part 5 is the part of al-Sham and Jerusalem; one sentence on a fish of Sidon is the reason. The title says «أجزاء مختارة».

## What was added

- **«حسن المحاضرة» of al-Suyuti** (`HUSN_MUHADARA`), five short lives: ابن يونس، عبد اللطيف البغدادي، ابن البيطار، ابن النفيس، ابن خلدون. Ed. Muhammad Abu al-Fadl Ibrahim, Cairo, 1st, 1387 / 1967, from OpenITI's
  Shamela copy, compared with two others.
- **ياقوت الحموي in «سير أعلام النبلاء»**. It says he spoke against a Companion and was driven out for it.

## Now

86 scholars, 33 of them of the other sciences; 14 books of biographies with 84 lives and 1,402 texts; «نزهة المشتاق» with 63 parts, 2,350 texts and 25 maps; 52 dictionaries, 250,132 entries. One source only is
left for the lives of الخوارزمي، الفرغاني، الجاحظ، المجريطي، ابن يونس، الإدريسي، ياقوت، ابن أبي أصيبعة.

## What stayed, and why

- A book that blames wine or a creed, or tells of a repentance, stays: al-Dhahabi on Ibn Sina, Ibn Khallikan on Ibn Bajja.
- «نزهة المشتاق» describes peoples as they were: nakedness, adultery told as a fault, a medicine in two or three plain words, and al-Idrisi's praise of King Roger, for whom he wrote.

## Checks

- **What stays is what was there**: every life compared with its text before the change: no difference, but three spellings of «عيون الأنباء» that went back to its base, since only one copy, from a Shia library, had others.
- **The files against the downloads**: the independent script, as before.
- **The database**: after the restart the removed books, the dictionary and the two scholars are not there; the API equals the files in all 15 books, no difference. Looked at: ياقوت, ابن خلدون in «حسن المحاضرة», and a part of «نزهة المشتاق» with its map, narrow, by day.
- **Backend**: 138 unit and 89 integration tests, two of them new, and the static checks. One integration test failed at first: it counts the lives of the list, 240 before and 238 now; it passed after its number was changed.
- **Web**: types, lint, 177 unit tests, the production build and 61 browser tests. One browser test failed at first: it counts the library's books, 42 before and 41 now; it passed after its number was changed. One unit test failed once while other checks ran beside it, and all passed in two runs after it; which one was not kept.

⚠ The first review, the day before the change, searched for indecent words only and missed wine, creed and the sect of the authors. This one read the lives whole; of «نزهة المشتاق» the parts with a doubtful word were read and
the rest was searched, not read whole. A student of knowledge should still read these pages before the public release.
