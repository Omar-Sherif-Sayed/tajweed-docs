# Reciters not yet in the app, and the ibtihalat (2026-12-06)

The author (2026-12-06): «عاوزين نضيف بردو قسم لكل المبتهلين مثل الشيخ سيد النقشبندي ونصر الدين طوبار وغيرهم · ونكمل بقية
القراء اللي نقدر نجيبهم · ايه بقية أسماء المقرئين اللي مش مستخدمينهم والمبتهلين؟»

## 1. Reciters — what mp3quran has that we do not use yet

Compared: mp3quran's own list (`tajweed-backend/src/main/resources/content/mp3quran/reciters-ar.json`, read
2026-11-22, re-checked unchanged on 2026-12-01: 244 reciters) with our catalogue
(`content/reviewed/recitations.csv`: 48 reciters, 69 mp3quran moshafs). **Every moshaf of the 48 reciters we have is
already in** — nothing of theirs is missing. The other **196 reciters** have:

| Group | Moshafs | Rule that would apply |
| --- | --- | --- |
| A. Hafs, complete (114 surahs) | 113 | can be added like the earlier ones: every file checked, timings checked where mp3quran has them |
| B. Other riwayat, complete | 36 | listening only, the riwayah said plainly (§6.7, as al-Husary's Warsh) |
| C. Incomplete (fewer than 114) | 81 | left out (the rule: a complete mushaf), unless the author asks for one by name (as Muhammad Rifaat) |

«Timings ✔» = mp3quran has per-ayah timings for that moshaf (the playing ayah is followed in the mushaf). ☐ Before
adding, the list is read again from mp3quran's live API (new reciters may have been added since).

### A. Hafs — complete (113)

| # | Reciter | English | mp3quran reciter / moshaf | Moshaf | Timings |
| --- | --- | --- | --- | --- | --- |
| 1 | أحمد الحواشي | Ahmad Al-Hawashi | 6 / 6 | حفص عن عاصم - مرتل | ✔ |
| 2 | أحمد السويلم | Ahmed Al-Swailem | 252 / 252 | حفص عن عاصم - مرتل |  |
| 3 | أحمد الطرابلسي | Ahmed Al-trabulsi | 201 / 201 | حفص عن عاصم - مرتل | ✔ |
| 4 | أحمد النفيس | Ahmad Al Nufais | 259 / 259 | حفص عن عاصم - مرتل | ✔ |
| 5 | أحمد خليل شاهين | Ahmad Shaheen | 256 / 256 | حفص عن عاصم - مرتل | ✔ |
| 6 | أحمد ديبان | Ahmad Deban | 265 / 265 | حفص عن عاصم - مرتل | ✔ |
| 7 | أحمد صابر | Ahmad Saber | 8 / 8 | حفص عن عاصم - مرتل | ✔ |
| 8 | أحمد عيسى المعصراوي | Ahmad Issa Al Maasaraawi | 278 / 289 | حفص عن عاصم - مرتل | ✔ |
| 9 | أكرم العلاقمي | Akram Alalaqmi | 10 / 10 | حفص عن عاصم - مرتل | ✔ |
| 10 | أنس العمادي | Anas Alemadi | 302 / 314 | حفص عن عاصم - مرتل | ✔ |
| 11 | إبراهيم الأخضر | Ibrahim Al-Akdar | 1 / 1 | حفص عن عاصم - مرتل | ✔ |
| 12 | إبراهيم الجرمي | Ibrahim Aljormy | 164 / 164 | حفص عن عاصم - مرتل |  |
| 13 | إبراهيم العسيري | Ibrahim Al-Asiri | 3 / 3 | حفص عن عاصم - مرتل | ✔ |
| 14 | الزين محمد أحمد | Alzain Mohammad Ahmad | 13 / 13 | حفص عن عاصم - مرتل | ✔ |
| 15 | بيشه وا قادر الكردي | Peshawa Qadr Al-Kurdi | 268 / 268 | حفص عن عاصم - مرتل | ✔ |
| 16 | توفيق الصايغ | Tawfeeq As-Sayegh | 17 / 17 | حفص عن عاصم - مرتل | ✔ |
| 17 | جمال شاكر عبدالله | Jamal Shaker Abdullah | 18 / 18 | حفص عن عاصم - مرتل |  |
| 18 | جمعان العصيمي | Jamaan Alosaimi | 181 / 181 | حفص عن عاصم - مرتل | ✔ |
| 19 | جنيد آدم عبدالله | Junaid Adam Abdullah | 21186 / 10908 | حفص عن عاصم - مرتل |  |
| 20 | حاتم فريد الواعر | Hatem Fareed Alwaer | 163 / 163 | حفص عن عاصم - مرتل |  |
| 21 | حسن الدغريري | Hassan Aldaghriri | 21183 / 10905 | حفص عن عاصم - مرتل | ✔ |
| 22 | حسن صالح | Hasan Saleh | 286 / 299 | حفص عن عاصم - مرتل | ✔ |
| 23 | خالد الزيادي | Khalid Alziyadi | 21187 / 10909 | حفص عن عاصم - مرتل |  |
| 24 | خالد القحطاني | Khaled Al-Qahtani | 21 / 21 | حفص عن عاصم - مرتل | ✔ |
| 25 | خالد المهنا | Khalid Almohana | 159 / 159 | حفص عن عاصم - مرتل | ✔ |
| 26 | خالد عبدالكافي | Khalid Abdulkafi | 22 / 22 | حفص عن عاصم - مرتل | ✔ |
| 27 | خالد كريم محمدي | Khalid Mohammadi | 283 / 295 | حفص عن عاصم - مرتل | ✔ |
| 28 | خليفة الطنيجي | Khalifa Altunaiji | 24 / 24 | حفص عن عاصم - مرتل | ✔ |
| 29 | داود حمزة | Dawood Hamza | 25 / 25 | حفص عن عاصم - مرتل | ✔ |
| 30 | رامي الدعيس | Rami Aldeais | 230 / 230 | حفص عن عاصم - مرتل |  |
| 31 | رعد محمد الكردي | Raad Al Kurdi | 221 / 221 | حفص عن عاصم - مرتل | ✔ |
| 32 | زكي داغستاني | Zaki Daghistani | 33 / 33 | حفص عن عاصم - مرتل | ✔ |
| 33 | سعد المقرن | Saad Almqren | 257 / 257 | حفص عن عاصم - مرتل |  |
| 34 | سلمان الصديق | Salman Alsadeiq | 285 / 298 | حفص عن عاصم - مرتل |  |
| 35 | سهل ياسين | Sahl Yassin | 32 / 32 | حفص عن عاصم - مرتل | ✔ |
| 36 | سيد أحمد هاشمي | Sayed Ahmad Hashemi | 282 / 294 | حفص عن عاصم - مرتل | ✔ |
| 37 | سيد رمضان | Sayeed Ramadan | 36 / 36 | حفص عن عاصم - مرتل |  |
| 38 | شيرزاد عبدالرحمن طاهر | Shirazad Taher | 38 / 38 | حفص عن عاصم - مرتل | ✔ |
| 39 | صابر عبدالحكم | Saber Abdulhakm | 39 / 326 | حفص عن عاصم - القصر - المصحف المعلم |  |
| 40 | صابر عبدالحكم | Saber Abdulhakm | 39 / 325 | حفص عن عاصم - بالتوسط - المصحف المجود |  |
| 41 | صابر عبدالحكم | Saber Abdulhakm | 39 / 322 | حفص عن عاصم - مرتل |  |
| 42 | صابر عبدالحكم | Saber Abdulhakm | 39 / 39 | حفص عن عاصم - مرتل | ✔ |
| 43 | صالح الشمراني | Saleh Alshamrani | 300 / 300 | حفص عن عاصم - مرتل | ✔ |
| 44 | صالح الصاهود | Saleh Alsahood | 40 / 40 | حفص عن عاصم - مرتل | ✔ |
| 45 | صالح القريشي | Saleh Alquraishi | 290 / 306 | حفص عن عاصم - مرتل |  |
| 46 | صالح الهبدان | Saleh Al-Habdan | 42 / 42 | حفص عن عاصم - مرتل | ✔ |
| 47 | صلاح الهاشم | Salah Alhashim | 44 / 44 | حفص عن عاصم - مرتل | ✔ |
| 48 | عادل ريان | Adel Ryyan | 48 / 48 | حفص عن عاصم - مرتل | ✔ |
| 49 | عاصم اللحیدان | Asim Al-Luhaidan | 21201 / 10922 | حفص عن عاصم - مرتل |  |
| 50 | عبدالإله بن عون | Abdulelah bin Aoun | 136 / 136 | حفص عن عاصم - مرتل |  |
| 51 | عبدالبارئ محمد | Abdulbari Mohammad | 50 / 50 | حفص عن عاصم - مرتل | ✔ |
| 52 | عبدالبديع غيلان | Abdulbadi Ghailan | 21148 / 10915 | حفص عن عاصم - مرتل |  |
| 53 | عبدالرحمن العوسي | Abdulrahman Aloosi | 225 / 225 | حفص عن عاصم - مرتل | ✔ |
| 54 | عبدالرحمن الماجد | Abdulrahman Al-Majed | 236 / 236 | حفص عن عاصم - مرتل | ✔ |
| 55 | عبدالرحمن بن عبدالرزاق البدر | Abdul Rahman bin Abdul Razzaq Al Badr | 21193 / 10913 | حفص عن عاصم - مرتل |  |
| 56 | عبدالعزيز الأحمد | Abdul Aziz Al-Ahmad | 55 / 55 | حفص عن عاصم - مرتل | ✔ |
| 57 | عبدالعزيز التركي | Abdulaziz Alturki | 79 / 282 | حفص عن عاصم - مرتل | ✔ |
| 58 | عبدالعزيز الزهراني | Abdulaziz Az-Zahrani | 56 / 56 | حفص عن عاصم - مرتل | ✔ |
| 59 | عبدالكريم الحازمي | Abdulkareem Alhazmi | 304 / 316 | حفص عن عاصم - مرتل |  |
| 60 | عبدالله البعيجان | Abdullah Albuajan | 58 / 58 | حفص عن عاصم - مرتل | ✔ |
| 61 | عبدالله الخلف | Abdullah Al-Khalaf | 244 / 244 | حفص عن عاصم - مرتل | ✔ |
| 62 | عبدالله القرافي | Abdullah Alqarafi | 21136 / 10914 | حفص عن عاصم - مرتل |  |
| 63 | عبدالله الكندري | Abdullah Al-Kandari | 202 / 202 | حفص عن عاصم - مرتل |  |
| 64 | عبدالله المطرود | Abdullah Al-Mattrod | 59 / 59 | حفص عن عاصم - مرتل | ✔ |
| 65 | عبدالله الموسى | Abdullah Al-Mousa | 243 / 243 | حفص عن عاصم - مرتل | ✔ |
| 66 | عبدالله عبدل | Abdullah Abdal | 98 / 284 | حفص عن عاصم - مرتل |  |
| 67 | عبدالله غيلان | Abdullah Qaulan | 63 / 63 | حفص عن عاصم - مرتل |  |
| 68 | عبدالله كامل | Abdullah Kamel | 267 / 267 | حفص عن عاصم - مرتل |  |
| 69 | عبدالمحسن الحارثي | Abdulmohsin Al-Harthy | 66 / 66 | حفص عن عاصم - مرتل | ✔ |
| 70 | عبدالمحسن العبيكان | Abdulmohsin Al-Obaikan | 69 / 69 | حفص عن عاصم - مرتل | ✔ |
| 71 | عبدالهادي أحمد كناكري | Abdulhadi Kanakeri | 70 / 70 | حفص عن عاصم - مرتل | ✔ |
| 72 | عبدالودود حنيف | Abdulwadood Haneef | 71 / 71 | حفص عن عاصم - مرتل | ✔ |
| 73 | عبدالولي الأركاني | Abdulwali Al-Arkani | 72 / 72 | حفص عن عاصم - مرتل | ✔ |
| 74 | علي حجاج السويسي | Ali Hajjaj Alsouasi | 77 / 77 | حفص عن عاصم - مرتل | ✔ |
| 75 | عليجان قوري حمدان | Alijon Qori | 21196 / 10917 | حفص عن عاصم - مرتل |  |
| 76 | عماد زهير حافظ | Emad Hafez | 78 / 78 | حفص عن عاصم - مرتل | ✔ |
| 77 | عمر الدريويز | Omar Al Darweez | 260 / 260 | حفص عن عاصم - مرتل |  |
| 78 | عيسى عمر سناكو | Issa Omar Sanankoua | 288 / 303 | حفص عن عاصم - مرتل | ✔ |
| 79 | فؤاد الخامري | Fouad Alkhamery | 281 / 293 | حفص عن عاصم - مرتل |  |
| 80 | فيصل الهاجري | Faisal Al-Hajry | 301 / 307 | حفص عن عاصم - مرتل |  |
| 81 | ماجد الزامل | Majed Al-Zamil | 139 / 139 | حفص عن عاصم - مرتل | ✔ |
| 82 | مال الله عبدالرحمن الجابر | Mal-Allah Abdulrhman Aljaber | 284 / 297 | حفص عن عاصم - مرتل |  |
| 83 | ماهر شخاشيرو | Maher Shakhashero | 149 / 149 | حفص عن عاصم - مرتل |  |
| 84 | محمد البخيت | Mohammad Albukheet | 250 / 250 | حفص عن عاصم - مرتل | ✔ |
| 85 | محمد الزبيدي | Mohammed Al-Zubaidi | 21197 / 10918 | حفص عن عاصم - مرتل |  |
| 86 | محمد الفقيه | Muhammad Al Faqih | 21184 / 10906 | حفص عن عاصم - مرتل |  |
| 87 | محمد برهجي | Muhammad Burhaji | 21181 / 340 | حفص عن عاصم - مرتل | ✔ |
| 88 | محمد خليل القارئ | Mohammad Khalil Al-Qari | 229 / 229 | حفص عن عاصم - مرتل | ✔ |
| 89 | محمد رشاد الشريف | Mohammad Rashad Alshareef | 198 / 198 | حفص عن عاصم - مرتل | ✔ |
| 90 | محمد صالح عالم شاه | Mohammad Saleh Alim Shah | 110 / 110 | حفص عن عاصم - مرتل | ✔ |
| 91 | محمد عبدالكريم | Mohammad Abdullkarem | 115 / 115 | حفص عن عاصم - مرتل | ✔ |
| 92 | محمد عثمان خان | Mohammed Osman Khan | 206 / 206 | حفص عن عاصم - مرتل |  |
| 93 | محمود الرفاعي | Mahmood Al rifai | 165 / 165 | حفص عن عاصم - مرتل |  |
| 94 | محمود حرفوش | Mahmoud Harfoush | 21202 / 10923 | حفص عن عاصم - مرتل |  |
| 95 | مختار الحاج | Mukhtar Al-Haj | 47 / 283 | حفص عن عاصم - مرتل |  |
| 96 | مصطفى اللاهوني | Mustafa Al-Lahoni | 126 / 126 | حفص عن عاصم - مرتل |  |
| 97 | مصطفى رعد العزاوي | Mustafa raad Alazawy | 127 / 127 | حفص عن عاصم - مرتل |  |
| 98 | معيض الحارثي | Moeedh Alharthi | 197 / 197 | حفص عن عاصم - مرتل |  |
| 99 | مفتاح السلطني | Muftah Alsaltany | 129 / 182 | حفص عن عاصم - مرتل |  |
| 100 | موسى بلال | Mousa Bilal | 161 / 161 | حفص عن عاصم - مرتل |  |
| 101 | ناصر العصفور | Nasser Alosfor | 248 / 248 | حفص عن عاصم - مرتل |  |
| 102 | ناصر الماجد | Nasser Almajed | 251 / 251 | حفص عن عاصم - مرتل |  |
| 103 | نبيل الرفاعي | Nabil Al Rifay | 87 / 87 | حفص عن عاصم - مرتل | ✔ |
| 104 | نذير المالكي | Nathier Almalki | 271 / 271 | حفص عن عاصم - مرتل |  |
| 105 | نعمة الحسان | Neamah Al-Hassan | 88 / 88 | حفص عن عاصم - مرتل | ✔ |
| 106 | هاشم أبو دلال | Hashim Abu Dalal | 280 / 292 | حفص عن عاصم - مرتل |  |
| 107 | هيثم الدخين | Haitham Aldukhain | 273 / 273 | حفص عن عاصم - تلاوة مميزة | ✔ |
| 108 | وديع اليمني | Wadeea Al-Yamani | 219 / 219 | حفص عن عاصم - مرتل | ✔ |
| 109 | ياسر القرشي | Yasser Al-Qurashi | 93 / 93 | حفص عن عاصم - مرتل |  |
| 110 | يحيى حوا | Yahya Hawwa | 96 / 96 | حفص عن عاصم - مرتل |  |
| 111 | يوسف الشويعي | Yousef Alshoaey | 97 / 97 | حفص عن عاصم - مرتل |  |
| 112 | يوسف العيدروس | Yusuf ALaidroos | 21182 / 10904 | حفص عن عاصم - تلاوة مميزة |  |
| 113 | يوسف بن نوح أحمد | Yousef Bin Noah Ahmad | 193 / 193 | حفص عن عاصم - مرتل | ✔ |

### B. Other riwayat — complete (36)

| # | Reciter | English | mp3quran reciter / moshaf | Moshaf | Timings |
| --- | --- | --- | --- | --- | --- |
| 1 | أحمد الطرابلسي | Ahmed Al-trabulsi | 201 / 199 | قالون عن نافع - مرتل |  |
| 2 | أحمد ديبان | Ahmad Deban | 265 / 301 | ورش عن نافع من طريق الأزرق - مرتل |  |
| 3 | أحمد ديبان | Ahmad Deban | 265 / 285 | الدوري عن أبي عمرو - مرتل |  |
| 4 | أحمد ديبان | Ahmad Deban | 265 / 280 | قالون عن نافع - مرتل |  |
| 5 | أحمد ديبان | Ahmad Deban | 265 / 279 | البزي عن ابن كثير - مرتل |  |
| 6 | أحمد ديبان | Ahmad Deban | 265 / 278 | قنبل عن ابن كثير - مرتل |  |
| 7 | أحمد ديبان | Ahmad Deban | 265 / 276 | شعبة  عن عاصم - مرتل |  |
| 8 | إبراهيم كشيدان | Ibrahim Kshidan | 279 / 291 | قالون عن نافع - مرتل |  |
| 9 | الدوكالي محمد العالم | Addokali Mohammad Alalim | 208 / 208 | قالون عن نافع - مرتل | ✔ |
| 10 | العيون الكوشي | Aloyoon Al-Koshi | 16 / 16 | ورش عن نافع - مرتل | ✔ |
| 11 | الفاتح محمد الزبير | Alfateh Alzubair | 211 / 211 | الدوري عن أبي عمرو - مرتل |  |
| 12 | القارئ ياسين | Al-Qaria Yassen | 14 / 14 | ورش عن نافع - مرتل | ✔ |
| 13 | رشيد بلعالية | Rachid Belalya | 27 / 27 | ورش عن نافع - مرتل |  |
| 14 | صابر عبدالحكم | Saber Abdulhakm | 39 / 330 | قالون عن نافع - بقصر المنفصل مع صلة ميم الجمع - المصحف المجود |  |
| 15 | صابر عبدالحكم | Saber Abdulhakm | 39 / 329 | قالون عن نافع - بالجمع - المصحف المجود |  |
| 16 | صابر عبدالحكم | Saber Abdulhakm | 39 / 328 | برواية الدوري عن أبي عمرو - بالجمع- - المصحف المجود |  |
| 17 | صابر عبدالحكم | Saber Abdulhakm | 39 / 327 | شعبة عن عاصم - المصحف المجود |  |
| 18 | صابر عبدالحكم | Saber Abdulhakm | 39 / 324 | الدوري عن أبي عمرو -التوسط- - مرتل |  |
| 19 | صابر عبدالحكم | Saber Abdulhakm | 39 / 323 | قالون عن نافع -بالقصر مع السكون- - مرتل |  |
| 20 | طارق عبدالغني دعوب | Tareq Abdulgani daawob | 212 / 212 | قالون عن نافع - مرتل |  |
| 21 | عبد المجيب بنكيران | Abdelmoujib Benkirane | 21199 / 10920 | ورش عن نافع - مرتل |  |
| 22 | عكاشة كميني | Okasha Kameny | 272 / 296 | البزي عن ابن كثير - مرتل | ✔ |
| 23 | محمد أبو سنينة | Muhammad Abu Sneina | 274 / 274 | قالون عن نافع - مرتل |  |
| 24 | محمد الأمين قنيوة | Mohammed Al-Amin Qeniwa | 275 / 275 | قالون عن نافع - مرتل |  |
| 25 | محمد سايد | Mohammad Saayed | 134 / 134 | ورش عن نافع - مرتل | ✔ |
| 26 | محمد عبدالحكيم سعيد العبدالله | Mohammad Al-Abdullah | 116 / 117 | الدوري عن الكسائي - مرتل |  |
| 27 | محمد عبدالحكيم سعيد العبدالله | Mohammad Al-Abdullah | 116 / 116 | البزي وقنبل عن ابن كثير - مرتل |  |
| 28 | محمد عبدالكريم | Mohammad Abdullkarem | 115 / 210 | ورش عن نافع من طريق أبي بكر الأصبهاني - مرتل |  |
| 29 | محمود الشيمي | Mahmood AlSheimy | 151 / 151 | الدوري عن الكسائي - مرتل |  |
| 30 | مروان العكري | Marwan Alakri | 237 / 287 | قالون عن نافع - مرتل |  |
| 31 | مصطفى غربي | Mustapha Gharbi | 21204 / 10926 | ورش عن نافع - مرتل |  |
| 32 | مفتاح السلطني | Muftah Alsaltany | 129 / 196 | ابن ذكوان عن ابن عامر - مرتل |  |
| 33 | مفتاح السلطني | Muftah Alsaltany | 129 / 180 | الدوري عن الكسائي - مرتل |  |
| 34 | مفتاح السلطني | Muftah Alsaltany | 129 / 129 | الدوري عن أبي عمرو - مرتل |  |
| 35 | وليد النائحي | Waleed Alnaehi | 91 / 91 | قالون عن نافع من طريق أبي نشيط - مرتل |  |
| 36 | ياسر المزروعي  | Yasser Al-Mazroyee | 95 / 95 | قراءة يعقوب الحضرمي بروايتي رويس وروح - مرتل |  |

### C. Incomplete (81) — most surahs first

| # | Reciter | English | mp3quran reciter / moshaf | Moshaf | Surahs | Timings |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | إبراهيم الشهري | Ibrahim Al-Shahri | 21191 / 10911 | حفص عن عاصم - مرتل | 113 |  |
| 2 | العشري عمران | Alashri Omran | 15 / 15 | حفص عن عاصم - مرتل | 113 |  |
| 3 | عبدالرحمن السويّد | Abdulrahman Alsuwayid | 135 / 135 | حفص عن عاصم - مرتل | 113 | ✔ |
| 4 | ماجد العنزي | Majed Al-Enezi | 100 / 100 | حفص عن عاصم - مرتل | 113 |  |
| 5 | هشام الهراز | Hicham Lharraz | 305 / 317 | ورش عن نافع - مرتل | 113 |  |
| 6 | محمد الأيراوي | Mohammad Al-Airawy | 104 / 104 | ورش عن نافع من طريق الأزرق - مرتل | 111 |  |
| 7 | أحمد الحذيفي | Ahmad Alhuthaifi | 205 / 205 | حفص عن عاصم - مرتل | 110 |  |
| 8 | محمد المنشد | Mohammad AlMonshed | 150 / 150 | حفص عن عاصم - مرتل | 110 |  |
| 9 | أحمد طالب بن حميد | Ahmad Talib bin Humaid | 137 / 137 | حفص عن عاصم - مرتل | 107 | ✔ |
| 10 | إبراهيم الجبرين | Ibrahim Al-Jebreen | 2 / 2 | حفص عن عاصم - مرتل | 107 |  |
| 11 | خالد الغامدي | Khalid Algamdi | 226 / 226 | حفص عن عاصم - مرتل | 102 |  |
| 12 | هيثم الجدعاني | Hitham Aljadani | 255 / 255 | حفص عن عاصم - مرتل | 101 |  |
| 13 | عبدالبارئ محمد | Abdulbari Mohammad | 50 / 169 | حفص عن عاصم - المصحف المعلم | 91 |  |
| 14 | هزاع البلوشي | Hazza Al-Balushi | 231 / 231 | حفص عن عاصم - مرتل | 91 |  |
| 15 | حمد الدغريري | Hamad Al Daghriri | 19 / 19 | حفص عن عاصم - مرتل | 88 |  |
| 16 | ياسر الفيلكاوي | Yasser Al-Faylakawi | 94 / 94 | حفص عن عاصم - مرتل | 87 |  |
| 17 | لافي العوني | Lafi Al-Oni | 85 / 85 | حفص عن عاصم - مرتل | 84 |  |
| 18 | عبدالله بخاري | Abdullah Bukhari | 29 / 281 | حفص عن عاصم - مرتل | 79 |  |
| 19 | فهد الكندري | Fahad Al-Kandari | 83 / 83 | حفص عن عاصم - مرتل | 77 |  |
| 20 | مفتاح السلطني | Muftah Alsaltany | 129 / 195 | شعبة  عن عاصم - مرتل | 77 |  |
| 21 | عثمان الأنصاري | Othman Al-Ansary | 216 / 216 | حفص عن عاصم - مرتل | 76 |  |
| 22 | سلمان العتيبي | Salman Alotaibi | 240 / 240 | حفص عن عاصم - مرتل | 75 |  |
| 23 | خالد الشريمي | Khalid Al-Shoraimy | 218 / 218 | حفص عن عاصم - مرتل | 73 |  |
| 24 | عبدالعزيز العسيري | Abdulaziz Alasiri | 263 / 263 | حفص عن عاصم - مرتل | 72 |  |
| 25 | الوليد الشمسان | Alwaleed Alshamsan | 21188 / 10910 | حفص عن عاصم - مرتل | 71 |  |
| 26 | عبدالله البريمي | Abdullah Al-Burimi | 57 / 57 | حفص عن عاصم - مرتل | 69 |  |
| 27 | ناصر العبيد | Nasser Al obaid | 166 / 166 | حفص عن عاصم - مرتل | 67 |  |
| 28 | رمضان شكور | Ramadan Shakoor | 227 / 227 | حفص عن عاصم - مرتل | 65 |  |
| 29 | شعبان الصياد | Shaban Al-Sayiaad | 37 / 37 | حفص عن عاصم - مرتل | 65 |  |
| 30 | يونس اسويلص | Younes Souilass | 264 / 264 | ورش عن نافع - مرتل | 65 |  |
| 31 | أحمد عيسى المعصراوي | Ahmad Issa Al Maasaraawi | 278 / 290 | قراءة يعقوب الحضرمي بروايتي رويس وروح - مرتل | 64 |  |
| 32 | خالد الشارخ | Khalid Alsharekh | 247 / 247 | حفص عن عاصم - مرتل | 64 |  |
| 33 | محمد البراك | Mohammed Al-Barrak | 105 / 105 | حفص عن عاصم - مرتل | 63 |  |
| 34 | حسين آل الشيخ | Hussain Alshaik | 162 / 162 | حفص عن عاصم - مرتل | 59 |  |
| 35 | وليد الدليمي | Walid Al-Dulaimi | 90 / 90 | حفص عن عاصم - مرتل | 58 |  |
| 36 | الحسيني العزازي | Alhusayni Al-Azazi | 11 / 11 | حفص عن عاصم - المصحف المعلم | 57 |  |
| 37 | سامي الدوسري | Sami Al-Dosari | 35 / 35 | حفص عن عاصم - مرتل | 53 |  |
| 38 | هارون بقائي | Haroon Baqai | 289 / 304 | حفص عن عاصم - مرتل | 51 |  |
| 39 | إبراهيم السعدان | Ibrahem Assadan | 204 / 204 | حفص عن عاصم - مرتل | 50 |  |
| 40 | رشيد إفراد | Rasheed Ifrad | 26 / 26 | ورش عن نافع - مرتل | 50 |  |
| 41 | صلاح مصلي | Salah Musali | 246 / 246 | حفص عن عاصم - مرتل | 49 |  |
| 42 | عبدالمجيد الأركاني | Abdulmajeed Al-Arkani | 228 / 228 | حفص عن عاصم - مرتل | 49 |  |
| 43 | فواز الكعبي | Fawaz Alkabi | 84 / 84 | حفص عن عاصم - مرتل | 49 |  |
| 44 | عبدالله الموسى | Abdullah Al-Mousa | 243 / 286 | حفص عن عاصم - المصحف المعلم | 38 |  |
| 45 | عكاشة كميني | Okasha Kameny | 272 / 272 | الدوري عن الكسائي - مرتل | 38 |  |
| 46 | أحمد ديبان | Ahmad Deban | 265 / 308 | ابن ذكوان عن ابن عامر - مرتل | 33 |  |
| 47 | صالح آل طالب | Saleh Al-Talib | 41 / 41 | حفص عن عاصم - مرتل | 32 |  |
| 48 | أحمد سعود | Ahmad Saud | 7 / 7 | حفص عن عاصم - مرتل | 30 |  |
| 49 | سامي الحسن | Sami Al-Hasn | 34 / 34 | حفص عن عاصم - مرتل | 28 |  |
| 50 | أحمد ديبان | Ahmad Deban | 265 / 312 | هشام عن ابي عامر - مرتل | 27 |  |
| 51 | يوسف الدغوش | Youssef Edghouch | 207 / 207 | حفص عن عاصم - مرتل | 26 |  |
| 52 | خالد الوهيبي | Khalid Al-Wehabi | 23 / 23 | حفص عن عاصم - مرتل | 25 |  |
| 53 | محمد ديبيروف | Mohammad Dibirov | 21200 / 10921 | حفص عن عاصم - مرتل | 24 |  |
| 54 | أحمد ديبان | Ahmad Deban | 265 / 309 | السوسي عن أبي عمرو - مرتل | 19 |  |
| 55 | عبدالعزيز سحيم | Abdelaziz sheim | 307 / 319 | ورش عن نافع - مرتل | 16 |  |
| 56 | علي أبو هاشم | Ali Abo-Hashim | 73 / 73 | حفص عن عاصم - مرتل | 14 |  |
| 57 | أحمد ديبان | Ahmad Deban | 265 / 310 | الدوري عن الكسائي - مرتل | 13 |  |
| 58 | عبدالغني عبدالله | Abdulghani Abdullah | 188 / 188 | حفص عن عاصم - مرتل | 13 |  |
| 59 | أحمد ديبان | Ahmad Deban | 265 / 313 | ابن جماز عن أبي جعفر - مرتل | 11 |  |
| 60 | عبدالله المشعل | Abdullah Al-Mishal | 306 / 318 | حفص عن عاصم - مرتل | 11 |  |
| 61 | واصل المذن | Wasel Almethen | 167 / 167 | حفص عن عاصم - مرتل | 9 |  |
| 62 | جمال الدين الزيلعي | Jamal Addeen Alzailaie | 194 / 194 | حفص عن عاصم - مرتل | 8 |  |
| 63 | فهد العتيبي | Fahad Al-Otaibi | 82 / 82 | حفص عن عاصم - مرتل | 8 |  |
| 64 | معمر الأندونيسي | Muamar (From Indonesia) | 128 / 128 | حفص عن عاصم - مرتل | 8 |  |
| 65 | أستاذ زامري | Ustaz Zamri | 154 / 154 | حفص عن عاصم - مرتل | 7 |  |
| 66 | زكريا حمامة | Zakaria Hamamah | 28 / 28 | حفص عن عاصم - مرتل | 7 |  |
| 67 | صلاح الهاشم | Salah Alhashim | 44 / 45 | قالون عن نافع - مرتل | 7 |  |
| 68 | عبدالملك العسكر | Abdulmalik Alaskar | 303 / 315 | حفص عن عاصم - مرتل | 7 |  |
| 69 | أحمد ديبان | Ahmad Deban | 265 / 311 | خلف عن حمزة - مرتل | 6 |  |
| 70 | رشيد بلعالية | Rachid Belalya | 27 / 261 | حفص عن عاصم - مرتل | 5 |  |
| 71 | محمد حفص علي | Mohammed Hafas Ali | 191 / 191 | حفص عن عاصم - مرتل | 5 |  |
| 72 | أخيل عبدالحي روا | Akhil Abdulhayy Rawa | 153 / 153 | حفص عن عاصم - مرتل | 4 |  |
| 73 | رضية عبدالرحمن | Rodziah Abdulrahman | 183 / 183 | حفص عن عاصم - مرتل | 4 |  |
| 74 | سابينة مامات | Sapinah Mamat | 185 / 185 | حفص عن عاصم - مرتل | 4 |  |
| 75 | سيدين عبدالرحمن | Saidin Abdulrahman | 187 / 187 | حفص عن عاصم - مرتل | 4 |  |
| 76 | عبدالله فهمي | Abdullah Fahmi | 189 / 189 | حفص عن عاصم - مرتل | 4 |  |
| 77 | عبدالمحسن العسكر | Abdulmohsin Al-Askar | 68 / 68 | حفص عن عاصم - مرتل | 4 |  |
| 78 | محمد خير النور | Muhammed Khairul Anuar | 192 / 192 | حفص عن عاصم - مرتل | 4 |  |
| 79 | محمد الحافظ | Muhammad Al-Hafiz | 190 / 190 | حفص عن عاصم - مرتل | 3 |  |
| 80 | وشيار حيدر اربيلي | Wishear Hayder Arbili | 209 / 209 | حفص عن عاصم - مرتل | 2 |  |
| 81 | رقية سولونق | Rogayah Sulong | 184 / 184 | حفص عن عاصم - مرتل | 1 |  |

## 2. The ibtihalat — المبتهلون

**What was looked for (2026-12-06):** recordings of the Egyptian mubtahilin — al-Sheikh Sayed al-Naqshabandi, Nasr
al-Din Tubar and others — from a source that owns them or allows their use.

- **mp3quran** has no ibtihalat (reciters and Quran radios only).
- **The recordings belong to the Egyptian Radio and Television (Maspero)** — most were made for the Egyptian radio and
  television, and «ماسبيرو زمان» re-broadcasts them. No official page of Maspero or of the Cairo Quran radio offers them
  for download or states their terms.
- **What exists online is gathered by third parties**: archive.org uploads (for example
  `archive.org/details/54696850`), nourelquran.com, al-azkar.com, sm3ha and similar sites — no owner, no licence.
  Under our rule (§6.8, §7.5) none of them can be used.
- **The only route is the owner**: letter 14 (the Egyptian Radio — the Egyptian sheikhs' recitations) gets the
  ibtihalat added as a second request. ⚠ Letter 14 still has no address (Maspero's site has no contact form that
  loads — 2026-12-01).
- **The words:** an ibtihal is a text sung by a person, not the Quran and not a hadith. Under §6.10 its words need a
  named source and must agree with the creed of أهل السنة والجماعة; some ibtihalat and tawashih contain phrases on which
  Sunni scholars differ (calling on the Prophet ﷺ, tawassul), so each one's words would be checked before it is shown —
  ☐ by whom, the author decides (there is no reviewer, §6.6).

**Mubtahilin to look for** (names only — nothing checked): سيد النقشبندي، نصر الدين طوبار، طه الفشني، علي محمود،
محمد عمران، محمد الهلباوي.

## 3. Questions for the author

1. **Group A** — add all 113 complete Hafs moshafs (each file checked first), or a list you choose? ✔ **The author (2026-12-07): all.**
2. **Group B** — add the 36 complete moshafs of other riwayat, listening only? ✔ **The author (2026-12-07): all.**
3. **Group C** — leave them out, or any of them by name? ✔ **The author (2026-12-07): «ضيفها عادي مافيش مشكلة» — added**,
   78 of 81 (`tajweed-backend` rows 245 – 322, each with its surahs listed). **Held: rows 73, 74 and 81 of the table (mp3quran 183,
   184, 185) — recitations by women**; scholars of the Sunnah differ on men listening to a woman's recitation, so they
   wait for the author's decision. ✔ **The author, the same day: «موافق علي ال 3 قارئات عادي ولو في غيرهم تمام» — added**
   (rows 323 – 325); all 81 of group C are now in. No other moshaf of mp3quran is left out.
4. **The ibtihalat section** — a new feature (F52 «الابتهالات»); it waits for the Egyptian Radio's permission
   (letter 14 + its address). Who checks the words of each ibtihal, and is one with a disputed phrase left out?
