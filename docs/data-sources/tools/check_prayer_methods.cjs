/*
 * Compares prayer-methods.json with an official timetable, minute by minute, using the applications' own library.
 *
 *   node check_prayer_methods.cjs <folder of the adhan package> <rows.json> [method]
 *
 * rows.json: { "<method> <city>": { lat, lng, tz, no: [names not published], rows: [[date, six minutes after midnight]] } }.
 * It is made from what the body publishes and stays out of the repository. For each time: the greatest difference and how
 * many days are within one minute.
 */
const A = require(process.argv[2]);
const { readFileSync } = require('fs');
const { join } = require('path');
const DATA = JSON.parse(readFileSync(join(__dirname, '..', 'prayer-methods.json'), 'utf8'));
const NAMES = ['fajr', 'sunrise', 'dhuhr', 'asr', 'maghrib', 'isha'];
let bad = 0;
for (const [name, t] of Object.entries(JSON.parse(readFileSync(process.argv[3], 'utf8')))) {
  const id = name.split(' ')[0];
  if (process.argv[4] && process.argv[4] !== id) continue;
  const m = DATA.methods[id];
  const place = new A.Coordinates(t.lat, t.lng);
  const p = new A.CalculationParameters('Other', m.fajrAngle, m.ishaAngle ?? 0, m.ishaInterval ?? 0);
  p.methodAdjustments = { fajr: 0, sunrise: 0, dhuhr: 0, asr: 0, maghrib: 0, isha: 0, ...m.adjustments };
  p.highLatitudeRule = A.HighLatitudeRule.recommended(place);
  const off = NAMES.map(() => []);
  for (const [day, ...published] of t.rows) {
    const [y, mo, d] = day.split('-').map(Number);
    const ours = new A.PrayerTimes(place, new Date(y, mo - 1, d), p);
    NAMES.forEach((n, i) => off[i].push((ours[n].getTime() - Date.UTC(y, mo - 1, d)) / 60000 + t.tz * 60 - published[i]));
  }
  const cells = NAMES.map((n, i) => {
    if (t.no?.includes(n)) return `${n} –`;
    const most = Math.max(...off[i].map(Math.abs));
    if (most > 1) bad++;
    return `${n} ${((100 * off[i].filter((x) => Math.abs(x) <= 1).length) / off[i].length).toFixed(1)}% (${Math.min(...off[i])}…${Math.max(...off[i])})`;
  });
  console.log(`${name}, ${t.rows.length} days: ${cells.join(' · ')}`);
}
console.log(bad ? `${bad} times go further than one minute` : 'every time within one minute');
