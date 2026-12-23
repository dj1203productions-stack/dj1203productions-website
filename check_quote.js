// Checks the instant estimate against the built pages: node check_quote.js
const fs = require('fs'), path = require('path');
const Q = require('./assets/quote.js'), P = Q.PRICES;
const dir = __dirname;
const strip = h => h.replace(/<[^>]+>/g, ' ').replace(/&amp;/g, '&').replace(/&ntilde;/g, 'ñ').replace(/&ndash;|&#8209;/g, '-').replace(/&rsquo;/g, "'").replace(/\s+/g, ' ');
const pk = fs.readFileSync(path.join(dir, 'packages.html'), 'utf8');
const book = strip(fs.readFileSync(path.join(dir, 'book.html'), 'utf8'));
let fails = 0, checks = 0;
const ok = (c, m) => { checks++; if (!c) { fails++; console.log('FAIL', m); } };
const $ = n => '$' + n.toLocaleString('en-US');
// every package card: name, price, hours
const cards = [...pk.matchAll(/<div class="card pkg[^"]*">(?:<span class=tag>[^<]*<\/span>)?<h3>(.*?)<\/h3><div class="price">(.*?)<\/div><div class="hrs">(.*?)<\/div>/g)]
  .map(m => ({ name: strip(m[1]).trim(), price: m[2], hrs: strip(m[3]).trim() }));
const calc = []; P.types.forEach(t => t.pkgs.forEach(p => calc.push(p)));
cards.filter(c => c.price !== 'Custom quote').forEach(c => {
  const p = calc.find(x => x.name === c.name);
  ok(p, 'package on site but not in calculator: ' + c.name);
  if (!p) return;
  ok($(p.price) === c.price, `${c.name}: calc ${$(p.price)} vs site ${c.price}`);
  ok(new RegExp('(^|\\D)' + p.hours + ' hours').test(c.hrs), `${c.name}: calc ${p.hours}h vs site "${c.hrs}"`);
  ok(!!p.upto === /^Up to/.test(c.hrs), `${c.name}: "up to" mismatch`);
});
ok(calc.length === cards.filter(c => c.price !== 'Custom quote').length, 'package count differs');
ok(/Corporate Events.*Custom quote/.test(strip(pk)), 'corporate is custom quote on site');
const s = strip(pk), A = P.addons;
const want = [
  ['Ceremony audio', $(A.ceremony)], ['Uplighting package', $(A.uplighting)],
  ['Additional PA speaker', `${$(A.paEach)} each / ${$(A.paPair)} pair`], ['Additional subwoofer', `${$(A.subEach)} each / ${$(A.subPair)} pair`],
  ['Moving head light', `${$(A.movingHead)} each`], ['Outdoor tent rental', $(A.tent)],
  ['Single totem (static or color-changing wash)', $(A.totemSingle)], ['Pair of matching totems', $(A.totemPair)],
  ['First 25 miles from ZIP 46628', 'Free'], ['26-50 miles', $(P.travel[1].fee)], ['51-75 miles', $(P.travel[2].fee)], ['76-100 miles', $(P.travel[3].fee)], ['Over 100 miles', 'Please call'],
  ['Extra hours before midnight', `${$(P.overtimeBeforeMidnight)}/hr`], ['After midnight', `${$(P.overtimeAfterMidnight)}/hr`],
  ['Stairs without elevator', `${$(P.stairsPerFlight)} per flight`], ['Carry 100-250 ft', $(P.carry[1].fee)], ['Carry 250-500 ft', $(P.carry[2].fee)], ['Carry 500+ ft', `${$(P.carry[3].fee)} or quoted`],
  ["New Year's Eve, Christmas Day", 'Double rate'], ["Christmas Eve, Thanksgiving, Fourth of July, Halloween", '+50%'], ["Memorial Day, Labor Day, St. Patrick's Day", '+25%'],
  ['Weddings & quinceañeras booked within 14 days', $(P.rushFee) + ' rush fee'],
];
want.forEach(([a, b]) => ok(s.includes(a + ' ' + b), `packages page row "${a}" = "${b}"`));
ok(s.includes('Billed in 30-minute increments'), 'overtime 30-min increments');
ok(book.includes(`$${P.overtimeBeforeMidnight}/hr until midnight, $${P.overtimeAfterMidnight}/hr after midnight`), 'agreement overtime matches');
ok(book.includes(`26-50 miles: +$${P.travel[1].fee}`) && book.includes(`51-75 miles: +$${P.travel[2].fee}`) && book.includes(`76-100 miles: +$${P.travel[3].fee}`) && book.includes('100+ miles: call for a quote'), 'agreement travel matches');
ok(book.includes(`stairs without elevator $${P.stairsPerFlight}/flight; carries of 100-250 ft $${P.carry[1].fee}, 250-500 ft $${P.carry[2].fee}, 500+ ft $${P.carry[3].fee}`), 'agreement load-in matches');
ok(book.includes('Outdoor Tent Rental, $' + A.tent), 'agreement tent matches');
const site = strip(fs.readFileSync(path.join(dir, 'index.html'), 'utf8'));
ok(site.includes('Free uplighting ($300 value) with any package booked by Dec 31, 2026') && A.uplighting === 300 && P.promoUntil === '2026-12-31', 'promo matches banner');
ok(book.includes('10% off any base package') && P.heroesPct === 10, 'heroes 10% matches');

// ---- scenarios ----
const T = '2026-12-22';
const base = { pa: 0, sub: 0, heads: 0, totems: 'none', stairs: 0, carry: 'none', discount: 'none' };
const est = q => Q.estimate(Object.assign({}, base, q), T);
const eq = (q, total, m) => { const r = est(q); ok(r.total === total, `${m}: got ${r.total}, want ${total} ${JSON.stringify(r.lines.map(l => [l.label, l.amt]))}`); return r; };
// every package at its own hours, no extras, in town: total = price
P.types.forEach(t => t.pkgs.forEach(p => eq({ type: t.id, pkg: p.id, date: '2027-06-12', start: 1140, end: 1140 + p.hours * 60, miles: 0 }, p.price, `${p.name} base`)));
// travel tiers
[[0, 0], [25, 0], [26, 150], [50, 150], [51, 300], [75, 300], [76, 450], [100, 450]].forEach(([mi, f]) => eq({ type: 'party', pkg: 'standard-event', date: '2027-06-12', start: 1140, end: 1320, miles: mi }, 600 + f, `travel ${mi} mi`));
ok(est({ type: 'party', miles: 101, start: 1140, end: 1320 }).call === 'distance', '101 miles -> call');
ok(est({ type: 'corporate' }).call === 'corporate', 'corporate -> call');
// overtime splits
eq({ type: 'party', pkg: 'standard-event', date: '2027-06-12', start: 1140, end: 1350, miles: 0 }, 725, '30 min OT before midnight');
eq({ type: 'party', pkg: 'standard-event', date: '2027-06-12', start: 1260, end: 60, miles: 0 }, 900, '1h OT after midnight (9pm start)');
eq({ type: 'wedding', pkg: 'value', date: '2027-06-12', start: 1080, end: 30, miles: 0 }, 1200 + 250 + 150, 'value 6pm-12:30: 1h before, 30 min after');
eq({ type: 'wedding', pkg: 'all-day', date: '2027-06-12', start: 720, end: 1380, miles: 0 }, 2750, 'all-day 11h: 1h OT');
eq({ type: 'school', pkg: 'prom-2', date: '2027-04-24', start: 1200, end: 1380, miles: 0 }, 1500, 'prom 2h +1h OT');
// holidays
eq({ type: 'party', pkg: 'standard-event', date: '2026-12-31', start: 1260, end: 1440, miles: 0 }, 1200, 'NYE double');
eq({ type: 'party', pkg: 'standard-event', date: '2027-12-25', start: 1140, end: 1320, miles: 0 }, 1200, 'Christmas double');
eq({ type: 'party', pkg: 'standard-event', date: '2027-10-31', start: 1140, end: 1320, miles: 0 }, 900, 'Halloween +50%');
eq({ type: 'party', pkg: 'standard-event', date: '2027-11-25', start: 1140, end: 1320, miles: 0 }, 900, 'Thanksgiving 2027 +50%');
eq({ type: 'party', pkg: 'standard-event', date: '2027-05-31', start: 1140, end: 1320, miles: 0 }, 750, 'Memorial Day 2027 +25%');
eq({ type: 'party', pkg: 'standard-event', date: '2027-09-06', start: 1140, end: 1320, miles: 0 }, 750, 'Labor Day 2027 +25%');
eq({ type: 'party', pkg: 'standard-event', date: '2027-03-17', start: 1140, end: 1320, miles: 0 }, 750, "St Patrick's +25%");
eq({ type: 'party', pkg: 'standard-event', date: '2027-07-04', start: 1140, end: 1320, miles: 0 }, 900, 'July 4 +50%');
eq({ type: 'party', pkg: 'standard-event', date: '2027-11-24', start: 1140, end: 1320, miles: 0 }, 600, 'day before Thanksgiving: no holiday');
// add-ons and pair pricing
ok(Q.pairPrice(1, 60, 100) === 60 && Q.pairPrice(2, 60, 100) === 100 && Q.pairPrice(3, 60, 100) === 160 && Q.pairPrice(4, 60, 100) === 200, 'PA pair pricing');
eq({ type: 'wedding', pkg: 'standard', date: '2027-06-12', start: 1080, end: 1440, miles: 0, uplighting: true, ceremony: true, pa: 3, sub: 2, heads: 2, totems: 'pair', tent: true }, 1500 + 300 + 300 + 160 + 125 + 150 + 275 + 150, 'all add-ons');
eq({ type: 'wedding', pkg: 'platinum', date: '2027-06-12', start: 1080, end: 1440, miles: 0, uplighting: true }, 2000, 'platinum already has uplighting');
eq({ type: 'wedding', pkg: 'all-day', date: '2027-06-12', start: 720, end: 1320, miles: 0, ceremony: true }, 2500, 'all-day already has ceremony audio');
eq({ type: 'party', pkg: 'standard-event', date: '2027-06-12', start: 1140, end: 1320, miles: 0, ceremony: true }, 600, 'ceremony only for weddings');
// load-in
eq({ type: 'party', pkg: 'standard-event', date: '2027-06-12', start: 1140, end: 1320, miles: 0, stairs: 2, carry: '250' }, 600 + 100 + 150, 'stairs + carry');
ok(est({ type: 'party', start: 1140, end: 1320, miles: 0, carry: '500' }).notes.some(n => /quoted/.test(n)), '500ft note');
// discounts: one only
eq({ type: 'wedding', pkg: 'value', date: '2027-06-12', start: 1080, end: 1380, miles: 0, discount: 'promo' }, 1200, 'promo adds free uplighting');
eq({ type: 'wedding', pkg: 'value', date: '2027-06-12', start: 1080, end: 1380, miles: 0, uplighting: true, discount: 'promo' }, 1200, 'promo with uplighting ticked, no double line');
eq({ type: 'wedding', pkg: 'value', date: '2027-06-12', start: 1080, end: 1380, miles: 0, discount: 'heroes' }, 1080, 'heroes 10%');
eq({ type: 'wedding', pkg: 'value', date: '2027-12-25', start: 1080, end: 1380, miles: 0, discount: 'heroes' }, 2400 - 120, 'heroes on base package, holiday applies');
eq({ type: 'school', pkg: 'high', date: '2027-04-24', start: 1200, end: 1380, miles: 0, discount: 'heroes' }, 1300, 'heroes not for school');
eq({ type: 'college', pkg: 'campus', date: '2027-04-24', start: 1200, end: 1440, miles: 0, discount: 'heroes' }, 1500, 'heroes not for college');
eq({ type: 'quince', pkg: 'quince', date: '2027-06-12', start: 1080, end: 1320, miles: 0, discount: 'heroes' }, 1170, 'heroes for quince');
eq({ type: 'school', pkg: 'high', date: '2027-04-24', start: 1200, end: 1380, miles: 0, discount: 'promo' }, 1300, 'promo no value on full-lighting package');
ok(Q.estimate(Object.assign({}, base, { type: 'wedding', pkg: 'value', date: '2027-06-12', start: 1080, end: 1380, miles: 0, discount: 'promo' }), '2027-01-01').total === 1200
   && !Q.estimate(Object.assign({}, base, { type: 'wedding', pkg: 'value', date: '2027-06-12', start: 1080, end: 1380, miles: 0, discount: 'promo' }), '2027-01-01').lines.some(l => l.discount), 'promo turns off Jan 1 2027');
ok(!Q.promoAvailable('wedding', 'value', '2027-01-01') && Q.promoAvailable('wedding', 'value', '2026-12-31') && !Q.promoAvailable('wedding', 'platinum', T), 'promoAvailable');
// rush + full payment
eq({ type: 'wedding', pkg: 'value', date: '2027-01-02', start: 1080, end: 1380, miles: 0 }, 1300, 'wedding within 14 days rush');
eq({ type: 'quince', pkg: 'quince', date: '2027-01-04', start: 1080, end: 1320, miles: 0 }, 1400, 'quince within 14 days rush');
eq({ type: 'party', pkg: 'standard-event', date: '2027-01-02', start: 1140, end: 1320, miles: 0 }, 600, 'party within 14 days no rush');
eq({ type: 'wedding', pkg: 'value', date: '2027-01-05', start: 1080, end: 1380, miles: 0 }, 1200, 'wedding 14 days out: no rush');
ok(est({ type: 'party', date: '2027-01-15', start: 1140, end: 1320, miles: 0 }).notes.some(n => /30 days/.test(n)), 'full pay note within 30 days');
ok(est({ type: 'party', date: '2026-12-01', start: 1140, end: 1320, miles: 0 }).notes.some(n => /passed/.test(n)), 'past date note');
// brute force: every type x package x hours x miles x holiday never NaN and never below 0
let n = 0;
P.types.filter(t => !t.call).forEach(t => t.pkgs.forEach(p => [480, 900, 1140, 1380].forEach(st => [1, 3, 5, 8, 12].forEach(h => [0, 30, 60, 90].forEach(mi => ['2027-06-12', '2026-12-31', '2027-10-31', '2027-05-31'].forEach(d => ['none', 'promo', 'heroes'].forEach(dc => {
  const r = est({ type: t.id, pkg: p.id, date: d, start: st, end: (st + h * 60) % 1440, miles: mi, discount: dc, uplighting: true, pa: 1, sub: 1, heads: 1, totems: 'single', tent: true, stairs: 1, carry: '100' });
  n++; ok(Number.isFinite(r.total) && r.total > 0 && Math.abs(r.lines.reduce((a, l) => a + l.amt, 0) - r.total) < 0.01, `combo ${t.id}/${p.id}/${st}/${h}/${mi}/${d}/${dc}`);
})))))));
console.log(`${checks} checks, ${fails} failed (${cards.length} package cards on the site, ${n} combinations)`);
process.exit(fails ? 1 : 0);
