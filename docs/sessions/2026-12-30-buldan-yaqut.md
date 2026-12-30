# «معجم البلدان» of Yaqut al-Hamawi, 2026-12-30 (Claude)

The author chose it: «معجم البلدان». Stations 11 – 17 of the lands had al-Idrisi alone, against R17.

## The author of the book

Yaqut (d. 626) is not a Shia; the opposite is told of him. «سير أعلام النبلاء», his life in the application, says «وتكلم في بعض الصحابة، فأهين وهرب إلى حلب»; the encyclopedias read say that it was Ali, may Allah be pleased with him, and that he had read books of the Kharijites. ⚠ The author is told of it: he decides whether the book stays.

## What entered

- **60 entries of about 12,000**, 231 texts, `BULDAN_YAQUT`, on the shelf of sciences and in his life. The title says «مداخل مختارة». The book has about a million words, too many to read in one day, and nothing enters unread (R22).
- An entry is whole, but for the hidden passages. The entries stand in the order of the book.
- From OpenITI: the edition of دار صادر, 1995; its editorial sections are not taken. Compared word by word with two other copies (دار الفكر); 19 slips of the base corrected where both others agree, listed in `corrections`.
- Four ayahs are marked. No table changed.

| Station of the lands | Entries, after al-Idrisi (560) |
| --- | --- |
| 1 – 5 | الحجاز · أحد · فلسطين · الشأم · اليمن، عدن |
| 6 – 10 | الأحساء · الفسطاط، أسوان، القاهرة · سفالة، مقدشو · بغداد · فارس، شيراز |
| 11 | خراسان، ما وراء النهر، بذخشان، بلخ، ترمذ، خوارزم، سرخس، غزنة، فرغانة، مرو الشاهجان، نيسابور، هراة |
| 12 · 13 | السند، الديبل، مولتان · غانة، التبر، كانم، كوكو |
| 14 | المغرب، إفريقية، بجاية، تلمسان، سبتة، سجلماسة، طنجة، القيروان، مراكش |
| 15 | الأندلس، إشبيلية، طليطلة، غرناطة، قرطبة، مالقة، المرية |
| 16 · 17 | صقلية، أقريطش، سردانية، عمورية، قبرس، قونية · أفرنجة، الأنكبردة، باشغرد، بلغار |

## What is hidden (R23), and what stayed out

- **14 passages in 8 entries**: verses on wine (فلسطين 3, الشأم 1), indecent words or nakedness (بلغار 2, هراة 1, مرو 1), a drink that makes drunk (بلغار 1), insults (خوارزم 1, فارس 1), a word against Ali and a verse on Siffin (خوارزم 1, الشأم 1), and the stars as a cause of long lives (نيسابور 1). The
  places only are written here.
- **Read and left out whole**: بخارى، سمرقند، طوس، نسا، فاس، بلنسية، سرقسطة، شاطبة، بلرم، كابل (indecent or wine verses); البربر، بربرة، زيلع، روس، الصين، قشمير، الزابج، نوبة، العراق (indecency, insults, legends); سرنديب، الروم، قسطنطينية، تونس، عمان (unsound tales, the stars, vows at a grave, the sects of a people).
- Yaqut tells some hadiths without a grade, one of them on مرو and one on فارس that scholars have questioned. They are shown as he wrote them, with nothing of ours (R15, R19).
- «طالعها…» in the coordinates taken from Ptolemy is left as it is.

## Left

- The rest of the book, the large entries first: مكة، المدينة، بيت المقدس، دمشق، حلب، مصر، الإسكندرية، البصرة، الكوفة، أصبهان، صنعاء.
- The private file is made by `tools/yq_*.py` of the private folder; the hidden sentences are there only.

## Checks

- **The data**: every text of the file is in the download letter for letter, but for the 19 corrections and the 14 hidden passages; the 60 chapters of the API equal the file; all 157 stations answer as the list says.
- **Backend**: 138 unit and 91 integration tests and the static checks.
- **Web**: types, lint, 178 unit tests, the production build. 63 browser tests: 61 passed at first; one still counted 42 books in the library (now 43), and one ran out of time while the backend's tests were running; both passed when run again alone. Looked at: Arabic and German, wide and phone.
