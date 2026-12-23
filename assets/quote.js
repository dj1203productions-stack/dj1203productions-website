/* DJ1203 Productions instant estimate. Every number here comes from the
   posted prices on packages.html and the service agreement on book.html.
   check_quote.py compares them against the built pages. */
(function (root) {
  var SIMPLE = 'simple', CHOICE = 'choice', FULL = 'full';
  var PRICES = {
    types: [
      { id: 'party', name: 'Birthday, holiday or private party', heroes: true, pkgs: [
        { id: 'standard-event', name: 'Standard Event', price: 600, hours: 3, upto: true, light: SIMPLE }] },
      { id: 'wedding', name: 'Wedding', heroes: true, rush: true, ceremony: true, pkgs: [
        { id: 'value', name: 'First Dance', price: 1200, hours: 5, light: SIMPLE },
        { id: 'standard', name: 'Celebration', price: 1500, hours: 6, light: SIMPLE },
        { id: 'platinum', name: 'Signature', price: 2000, hours: 6, light: FULL },
        { id: 'all-day', name: 'Grand Affair', price: 2500, hours: 10, upto: true, light: FULL, ceremonyIncluded: true }] },
      { id: 'school', name: 'School, church or youth dance', pkgs: [
        { id: 'elementary', name: 'Elementary', price: 700, hours: 3, upto: true, light: CHOICE },
        { id: 'church', name: 'Church Dance', price: 700, hours: 3, upto: true, light: CHOICE },
        { id: 'middle', name: 'Middle School', price: 1000, hours: 3, light: FULL },
        { id: 'high', name: 'High School', price: 1300, hours: 3, light: FULL },
        { id: 'prom-2', name: 'Prom / Homecoming (2 hours)', price: 1250, hours: 2, light: FULL },
        { id: 'prom-4', name: 'Prom / Homecoming (4 hours)', price: 1500, hours: 4, light: FULL }] },
      { id: 'college', name: 'College event', pkgs: [
        { id: 'small-campus', name: 'Small Campus & Greek Life', price: 1300, hours: 3, light: FULL },
        { id: 'campus', name: 'Campus Events & Formals', price: 1500, hours: 4, light: FULL }] },
      { id: 'quince', name: 'Quinceañera', heroes: true, rush: true, pkgs: [
        { id: 'quince', name: 'Quinceañera', price: 1300, hours: 4, light: 'none' }] },
      { id: 'corporate', name: 'Corporate event', call: true, pkgs: [] }
    ],
    overtimeBeforeMidnight: 250,
    overtimeAfterMidnight: 300,
    travel: [ { upTo: 25, fee: 0 }, { upTo: 50, fee: 150 }, { upTo: 75, fee: 300 }, { upTo: 100, fee: 450 } ],
    towns: [ ['South Bend', 0], ['Mishawaka', 5], ['Granger', 10], ['Elkhart', 16], ['Goshen', 30], ['Culver', 40], ['Kalamazoo', 70], ['Fort Wayne', 90] ],
    stairsPerFlight: 50,
    carry: [ { id: 'none', label: 'Under 100 ft', fee: 0 }, { id: '100', label: '100 to 250 ft', fee: 75 },
             { id: '250', label: '250 to 500 ft', fee: 150 }, { id: '500', label: '500 ft or more', fee: 250 } ],
    addons: { uplighting: 300, ceremony: 300, paEach: 60, paPair: 100, subEach: 75, subPair: 125,
              movingHead: 75, totemSingle: 150, totemPair: 275, tent: 150 },
    rushFee: 100, rushDays: 14, fullPayDays: 30,
    heroesPct: 10,
    promoUntil: '2026-12-31'
  };

  function pad(n) { return (n < 10 ? '0' : '') + n; }
  function iso(d) { return d.getFullYear() + '-' + pad(d.getMonth() + 1) + '-' + pad(d.getDate()); }
  function nthWeekday(y, m, wd, n) { var d = new Date(y, m, 1); var off = (wd - d.getDay() + 7) % 7; return new Date(y, m, 1 + off + 7 * (n - 1)); }
  function lastWeekday(y, m, wd) { var d = new Date(y, m + 1, 0); return new Date(y, m, d.getDate() - ((d.getDay() - wd + 7) % 7)); }

  // Holiday rates from the Travel & Policies section.
  function holiday(dateStr) {
    if (!dateStr) return null;
    var p = dateStr.split('-'), y = +p[0], md = p[1] + '-' + p[2];
    if (md === '12-31') return { name: "New Year's Eve", mult: 2, label: 'double rate' };
    if (md === '12-25') return { name: 'Christmas Day', mult: 2, label: 'double rate' };
    if (md === '12-24') return { name: 'Christmas Eve', mult: 1.5, label: '+50%' };
    if (md === '07-04') return { name: 'Fourth of July', mult: 1.5, label: '+50%' };
    if (md === '10-31') return { name: 'Halloween', mult: 1.5, label: '+50%' };
    if (dateStr === iso(nthWeekday(y, 10, 4, 4))) return { name: 'Thanksgiving', mult: 1.5, label: '+50%' };
    if (dateStr === iso(lastWeekday(y, 4, 1))) return { name: 'Memorial Day', mult: 1.25, label: '+25%' };
    if (dateStr === iso(nthWeekday(y, 8, 1, 1))) return { name: 'Labor Day', mult: 1.25, label: '+25%' };
    if (md === '03-17') return { name: "St. Patrick's Day", mult: 1.25, label: '+25%' };
    return null;
  }

  function travelFee(miles) {
    for (var i = 0; i < PRICES.travel.length; i++) if (miles <= PRICES.travel[i].upTo) return PRICES.travel[i].fee;
    return null; // over 100 miles: call
  }
  function pairPrice(qty, each, pair) { return Math.floor(qty / 2) * pair + (qty % 2) * each; }
  function daysBetween(a, b) { // b - a, in whole days, both YYYY-MM-DD
    var pa = a.split('-'), pb = b.split('-');
    return Math.round((Date.UTC(+pb[0], pb[1] - 1, +pb[2]) - Date.UTC(+pa[0], pa[1] - 1, +pa[2])) / 864e5);
  }
  function findType(id) { for (var i = 0; i < PRICES.types.length; i++) if (PRICES.types[i].id === id) return PRICES.types[i]; return null; }

  /* input: {type, pkg, date, start, end (minutes after midnight), miles, stairs, carry,
             uplighting, ceremony, pa, sub, heads, totems ('none'|'single'|'pair'), tent, discount ('none'|'promo'|'heroes')}
     today: 'YYYY-MM-DD' */
  function estimate(q, today) {
    var t = findType(q.type), out = { lines: [], notes: [], call: null, total: 0 };
    if (!t) return out;
    if (t.call) { out.call = 'corporate'; return out; }
    var pk = null;
    for (var i = 0; i < t.pkgs.length; i++) if (t.pkgs[i].id === q.pkg) pk = t.pkgs[i];
    if (!pk) pk = t.pkgs[0];
    out.pkg = pk;
    var miles = Math.max(0, +q.miles || 0);
    var tf = travelFee(miles);
    if (tf === null) { out.call = 'distance'; return out; }

    var hol = holiday(q.date);
    var base = pk.price, pkgPrice = hol ? Math.round(base * hol.mult) : base;
    out.lines.push({ label: pk.name + ' package (' + (pk.upto ? 'up to ' : '') + pk.hours + ' hours)', amt: base });
    if (hol) out.lines.push({ label: hol.name + ' holiday rate (' + hol.label + ' on the package)', amt: pkgPrice - base });

    // Overtime: hours past the package, billed in 30-minute steps, $250/hr before midnight, $300/hr after.
    var start = q.start, end = q.end;
    if (start != null && end != null) {
      if (end <= start) end += 1440;
      var dur = end - start;
      out.minutes = dur;
      var otStart = start + pk.hours * 60;
      if (end > otStart) {
        var before = Math.max(0, Math.min(end, 1440) - otStart);
        var after = Math.max(0, end - Math.max(otStart, 1440));
        if (before > 0) out.lines.push({ label: 'Extra time before midnight (' + hrs(before) + ' at $' + PRICES.overtimeBeforeMidnight + '/hr)', amt: before / 60 * PRICES.overtimeBeforeMidnight });
        if (after > 0) out.lines.push({ label: 'Extra time after midnight (' + hrs(after) + ' at $' + PRICES.overtimeAfterMidnight + '/hr)', amt: after / 60 * PRICES.overtimeAfterMidnight });
      }
    }

    var A = PRICES.addons;
    var hasUplights = pk.light === FULL;
    if (q.uplighting && !hasUplights) out.lines.push({ label: 'Uplighting package', amt: A.uplighting, id: 'uplighting' });
    if (q.ceremony && t.ceremony && !pk.ceremonyIncluded) out.lines.push({ label: 'Ceremony audio', amt: A.ceremony });
    if (q.pa > 0) out.lines.push({ label: 'Additional PA speaker' + (q.pa > 1 ? 's (' + q.pa + ')' : ''), amt: pairPrice(q.pa, A.paEach, A.paPair) });
    if (q.sub > 0) out.lines.push({ label: 'Additional subwoofer' + (q.sub > 1 ? 's (' + q.sub + ')' : ''), amt: pairPrice(q.sub, A.subEach, A.subPair) });
    if (q.heads > 0) out.lines.push({ label: 'Moving head light' + (q.heads > 1 ? 's (' + q.heads + ')' : ''), amt: q.heads * A.movingHead });
    if (q.totems === 'single') out.lines.push({ label: 'Single totem', amt: A.totemSingle });
    if (q.totems === 'pair') out.lines.push({ label: 'Pair of matching totems', amt: A.totemPair });
    if (q.tent) out.lines.push({ label: 'Outdoor tent rental', amt: A.tent });

    var town = '';
    for (var j = 0; j < PRICES.towns.length; j++) if (PRICES.towns[j][1] === miles && miles > 0) town = PRICES.towns[j][0];
    out.lines.push({ label: 'Travel' + (miles ? ' (' + (town ? town + ', about ' : '') + miles + ' miles)' : ' (within 25 miles)'), amt: tf, travel: true });

    var stairs = Math.max(0, Math.floor(+q.stairs || 0));
    if (stairs > 0) out.lines.push({ label: 'Stairs without elevator (' + stairs + ' flight' + (stairs > 1 ? 's' : '') + ')', amt: stairs * PRICES.stairsPerFlight });
    var carry = null;
    for (var k = 0; k < PRICES.carry.length; k++) if (PRICES.carry[k].id === q.carry) carry = PRICES.carry[k];
    if (carry && carry.fee) out.lines.push({ label: 'Long carry, ' + carry.label.toLowerCase(), amt: carry.fee });
    if (carry && carry.id === '500') out.notes.push('Carries of 500 ft or more are $250 or quoted, depending on the venue.');

    // One offer per booking, chosen by the visitor: free uplighting (booked by Dec 31, 2026)
    // or Hometown Heroes, 10% off the base package for personal events.
    var promoOn = today <= PRICES.promoUntil;
    if (q.discount === 'promo' && promoOn && !hasUplights) {
      if (!q.uplighting) out.lines.push({ label: 'Uplighting package', amt: A.uplighting, id: 'uplighting' });
      out.lines.push({ label: 'Free uplighting when you book by Dec 31, 2026', amt: -A.uplighting, discount: true });
      out.discount = 'promo';
    } else if (q.discount === 'heroes' && t.heroes) {
      out.lines.push({ label: 'Hometown Heroes, 10% off the package', amt: -Math.round(base * PRICES.heroesPct) / 100, discount: true });
      out.notes.push('Just show a valid ID or proof of service when you book. We don\u2019t copy, save or keep your ID or any of its details.');
      out.discount = 'heroes';
    }

    if (q.date && today) {
      var days = daysBetween(today, q.date);
      out.daysOut = days;
      if (days < 0) out.notes.push('That date has already passed. Pick your event date to get an accurate estimate.');
      else {
        if (t.rush && days < PRICES.rushDays) out.lines.push({ label: 'Rush fee (booked within 14 days)', amt: PRICES.rushFee });
        if (days < PRICES.fullPayDays) out.notes.push('Your event is less than 30 days away, so the full amount is due when you sign.');
      }
    }
    var sum = 0;
    for (var m = 0; m < out.lines.length; m++) sum += out.lines[m].amt;
    out.total = Math.round(sum * 100) / 100;
    out.retainer = Math.round(out.total * 50) / 100;
    return out;
  }
  function hrs(min) { if (min === 30) return '30 minutes'; var h = min / 60; return h === 1 ? '1 hour' : (h % 1 ? h.toFixed(1) : h) + ' hours'; }

  function promoAvailable(typeId, pkgId, today) { var t = findType(typeId); if (!t || t.call || today > PRICES.promoUntil) return false; var p = t.pkgs.filter(function (x) { return x.id === pkgId; })[0] || t.pkgs[0]; return p.light !== FULL; }
  var api = { PRICES: PRICES, estimate: estimate, holiday: holiday, travelFee: travelFee, pairPrice: pairPrice, promoAvailable: promoAvailable };
  if (typeof module !== 'undefined' && module.exports) { module.exports = api; return; }
  root.DJQuote = api;

  // ---------- page wiring ----------
  var $ = function (id) { return document.getElementById(id); };
  var form = $('qform'); if (!form) return;
  function money(n) { var neg = n < 0; n = Math.abs(n); var s = n % 1 ? n.toFixed(2) : String(n); return (neg ? '\u2212$' : '$') + s.replace(/\B(?=(\d{3})+(?!\d))/g, ','); }
  function timeLabel(min) { min = min % 1440; var h = Math.floor(min / 60), mm = min % 60, ap = h < 12 ? 'AM' : 'PM'; h = h % 12 || 12; return h + ':' + pad(mm) + ' ' + ap; }
  function todayStr() { return iso(new Date()); }

  // fill selects
  var typeSel = $('q-type');
  PRICES.types.forEach(function (t) { var o = document.createElement('option'); o.value = t.id; o.textContent = t.name; typeSel.appendChild(o); });
  function fillTimes(sel, from, to, def) { for (var m = from; m <= to; m += 30) { var o = document.createElement('option'); o.value = m; o.textContent = timeLabel(m) + (m >= 1440 ? ' (next day)' : ''); if (m === def) o.selected = true; sel.appendChild(o); } }
  fillTimes($('q-start'), 8 * 60, 23 * 60 + 30, 19 * 60);
  var typesBox = $('q-types');
  typesBox.innerHTML = PRICES.types.map(function (t) {
    var lo = t.pkgs.length ? Math.min.apply(null, t.pkgs.map(function (p) { return p.price; })) : 0;
    var sub = t.call ? 'Custom quote' : (t.pkgs.length > 1 ? 'from ' : '') + money(lo);
    return '<button type="button" class="qtile qtype" role="radio" aria-checked="false" data-type="' + t.id + '"><b>' + esc(t.name) + '</b><strong>' + sub + '</strong></button>';
  }).join('');
  typesBox.onclick = function (e) { var b = e.target.closest('[data-type]'); if (!b) return; typeSel.value = b.dataset.type; typeSel.onchange(); };
  var A = PRICES.addons;
  var TILES = [
    { id: 'q-cer', kind: 'check', name: 'Ceremony audio', price: money(A.ceremony), desc: 'Mics and speakers for your ceremony', show: function (t, p) { return t.ceremony && !p.ceremonyIncluded; } },
    { id: 'q-pa', kind: 'qty', max: 4, name: 'Extra PA speaker', price: money(A.paEach) + ' each, ' + money(A.paPair) + ' a pair', desc: 'More coverage for big rooms' },
    { id: 'q-sub', kind: 'qty', max: 4, name: 'Extra subwoofer', price: money(A.subEach) + ' each, ' + money(A.subPair) + ' a pair', desc: 'More bass on the dance floor' },
    { id: 'q-heads', kind: 'qty', max: 6, name: 'Moving head light', price: money(A.movingHead) + ' each', desc: 'Beams that sweep the dance floor' },
    { id: 'q-totems', kind: 'opt', value: 'single', name: 'Single totem', price: money(A.totemSingle), desc: 'Truss column with color wash' },
    { id: 'q-totems', kind: 'opt', value: 'pair', name: 'Pair of totems', price: money(A.totemPair), desc: 'Matching columns that frame the booth' },
    { id: 'q-tent', kind: 'check', name: 'Outdoor tent', price: money(A.tent), desc: 'Overhead shelter for the DJ setup' }
  ];
  var UPTILE = { id: 'q-up', kind: 'check', name: 'Uplighting', price: money(A.uplighting), desc: 'Wireless lights that wash the walls in your colors' };
  function tileHTML(d, i) {
    return '<div class="qtile qadd" data-i="' + i + '"><button type="button" class="qadd-main" aria-pressed="false"><span class="qcheck" aria-hidden="true"></span><b>' + esc(d.name) + '</b><em>' + esc(d.desc) + '</em><strong>' + esc(d.price) + '</strong><i class="qpromo"></i></button>'
      + (d.kind === 'qty' ? '<div class="qstep"><button type="button" data-d="-1" aria-label="One less ' + esc(d.name) + '">&minus;</button><output>0</output><button type="button" data-d="1" aria-label="One more ' + esc(d.name) + '">+</button></div>' : '') + '</div>';
  }
  $('q-tiles').innerHTML = TILES.map(tileHTML).join('');
  $('up-row').innerHTML = tileHTML(UPTILE, 'up');
  function promoPicked() { var r = form.querySelector('input[name=disc]:checked'); return r && r.value === 'promo' && !$('d-promo').hidden; }
  function tileDef(el) { var i = el.dataset.i; return i === 'up' ? UPTILE : TILES[+i]; }
  function tileVal(d) { var e = $(d.id); if (d === UPTILE && promoPicked()) return true; return d.kind === 'check' ? e.checked : d.kind === 'qty' ? +e.value : e.value === d.value; }
  function setTile(d, v) {
    var e = $(d.id);
    if (d.kind === 'check') e.checked = v;
    else if (d.kind === 'qty') e.value = String(Math.max(0, Math.min(d.max, v)));
    else e.value = v ? d.value : 'none';
    e.dispatchEvent(new Event('change', { bubbles: true }));
  }
  function tileClick(e) {
    var t = e.target.closest('.qadd'); if (!t) return;
    var d = tileDef(t), step = e.target.closest('[data-d]');
    if (step) setTile(d, +$(d.id).value + +step.dataset.d);
    else if (d.kind === 'qty') setTile(d, +$(d.id).value > 0 ? 0 : 1);
    else if (d === UPTILE && promoPicked()) { $('q-d0').checked = true; setTile(d, false); }
    else setTile(d, !tileVal(d));
  }
  $('q-tiles').onclick = tileClick; $('up-row').onclick = tileClick;
  function syncTiles(t, pk, promoOn) {
    [].forEach.call(document.querySelectorAll('.qadd'), function (el) {
      var d = tileDef(el), v = tileVal(d), on = d.kind === 'qty' ? v > 0 : v;
      if (d.show) el.hidden = !(t && pk && d.show(t, pk));
      el.classList.toggle('on', !!on);
      el.querySelector('.qadd-main').setAttribute('aria-pressed', on ? 'true' : 'false');
      if (d.kind === 'qty') el.querySelector('output').textContent = v;
      if (d === UPTILE) el.querySelector('.qpromo').textContent = promoOn ? 'Free with the holiday offer' : '';
    });
    [].forEach.call(typesBox.children, function (b) { var on = b.dataset.type === typeSel.value; b.classList.toggle('on', on); b.setAttribute('aria-checked', on ? 'true' : 'false'); });
  }
  var townSel = $('q-town');
  PRICES.towns.forEach(function (t) { var o = document.createElement('option'); o.value = t[1]; o.textContent = t[0] + (t[1] ? ' (about ' + t[1] + ' miles)' : ' (home base)'); townSel.appendChild(o); });
  var o2 = document.createElement('option'); o2.value = 'other'; o2.textContent = 'Somewhere else (enter miles)'; townSel.appendChild(o2);
  var carrySel = $('q-carry');
  PRICES.carry.forEach(function (c) { var o = document.createElement('option'); o.value = c.id; o.textContent = c.label + (c.fee ? ' (+$' + c.fee + (c.id === '500' ? ' or quoted' : '') + ')' : ''); carrySel.appendChild(o); });
  $('q-date').min = todayStr();

  function renderPkgs() {
    var t = findType(typeSel.value), box = $('q-pkgs'), cur = (form.querySelector('input[name=pkg]:checked') || {}).value;
    box.innerHTML = '';
    $('pkg-field').hidden = !!t.call;
    t.pkgs.forEach(function (p, i) {
      var l = document.createElement('label'); l.className = 'qpkg';
      l.innerHTML = '<input type="radio" name="pkg" value="' + p.id + '"><span><b></b><em></em></span><strong>' + money(p.price) + '</strong>';
      l.querySelector('b').textContent = p.name;
      l.querySelector('em').textContent = (p.upto ? 'Up to ' : '') + p.hours + ' hours' + (p.light === FULL ? ', full production lighting' : p.light === CHOICE ? ', uplighting or totems' : p.light === SIMPLE ? ', simple lighting' : '');
      box.appendChild(l);
      if (p.id === cur || (!t.pkgs.some(function (x) { return x.id === cur; }) && i === 0)) l.querySelector('input').checked = true;
    });
    $('ceremony-row').hidden = !t.ceremony;
  }
  function renderEnd() {
    var sel = $('q-end'), start = +$('q-start').value, cur = +sel.value || null;
    var t = findType(typeSel.value), pk = currentPkg(t);
    var def = start + (pk ? pk.hours * 60 : 180);
    if (cur != null && cur <= start) cur += 1440;
    sel.innerHTML = '';
    fillTimes(sel, start + 60, start + 14 * 60, (cur && cur > start && cur <= start + 840) ? cur : def);
  }
  function currentPkg(t) { var v = (form.querySelector('input[name=pkg]:checked') || {}).value; for (var i = 0; t && i < t.pkgs.length; i++) if (t.pkgs[i].id === v) return t.pkgs[i]; return t && t.pkgs[0]; }
  function read() {
    var town = townSel.value;
    return { type: typeSel.value, pkg: (form.querySelector('input[name=pkg]:checked') || {}).value, date: $('q-date').value,
      start: +$('q-start').value, end: +$('q-end').value,
      miles: town === 'other' ? Math.ceil(+$('q-miles').value || 0) : +town,
      stairs: +$('q-stairs').value, carry: carrySel.value,
      uplighting: $('q-up').checked, ceremony: $('q-cer').checked, pa: +$('q-pa').value, sub: +$('q-sub').value,
      heads: +$('q-heads').value, totems: $('q-totems').value, tent: $('q-tent').checked, discount: (form.querySelector('input[name=disc]:checked') || {}).value || 'none' };
  }
  var last = null;
  function update() {
    var q = read(), r = estimate(q, todayStr()), t = findType(q.type);
    $('miles-row').hidden = townSel.value !== 'other';
    var pk = currentPkg(t);
    $('up-row').hidden = !!(pk && pk.light === FULL);
    var promoOk = promoAvailable(q.type, q.pkg, todayStr());
    $('d-promo').hidden = !promoOk; $('d-heroes').hidden = !t.heroes;
    var dsel = form.querySelector('input[name=disc]:checked');
    if (dsel && ((dsel.value === 'promo' && !promoOk) || (dsel.value === 'heroes' && !t.heroes))) { form.querySelector('input[name=disc][value=none]').checked = true; q = read(); r = estimate(q, todayStr()); }
    $('disc-field').hidden = !promoOk && !t.heroes;
    $('q-ld').hidden = $('up-row').hidden && $('disc-field').hidden;
    syncTiles(t, pk, promoOk && q.discount === 'promo');
    renderAvail(q.date);
    var out = $('q-out');
    if (r.call) {
      out.innerHTML = '<h3>Let\u2019s talk about this one</h3><p class="muted">' + (r.call === 'corporate'
        ? 'Corporate events are quoted case by case, based on your hours, headcount, venue and what you need for sound and staging.'
        : 'Events more than 100 miles from South Bend are quoted by the trip, including travel days and lodging.') + '</p>'
        + '<div class="qcta"><a class="btn" href="book.html">Request a quote</a><a class="btn ghost" href="tel:2196084119">Call (219) 608-4119</a></div>';
      $('q-bar-total').textContent = 'Custom quote'; $('q-bar-go').textContent = 'Request a quote';
      last = null; return;
    }
    var h = '<p class="qlabel">Your ' + esc(pk.name) + ' estimate</p><div class="qtotal">' + money(r.total) + '</div>';
    if (r.minutes) h += '<p class="qsub">' + timeLabel(q.start) + ' to ' + timeLabel(q.end) + ', ' + hrs(r.minutes) + (q.date ? ', ' + new Date(q.date + 'T12:00').toLocaleDateString('en-US', { weekday: 'short', month: 'short', day: 'numeric', year: 'numeric' }) : '') + '</p>';
    h += '<table class="rates qlines">' + r.lines.map(function (l) { return '<tr' + (l.discount ? ' class="disc"' : '') + '><td>' + esc(l.label) + '</td><td>' + (l.travel && !l.amt ? 'Free' : money(l.amt)) + '</td></tr>'; }).join('') + '</table>';
    h += '<p class="qsub">50% retainer locks your date: <b>' + money(r.retainer) + '</b>. The balance is due 14 days before the event.</p>';
    r.notes.forEach(function (n) { h += '<p class="qnote">' + esc(n) + '</p>'; });
    h += '<p class="qdisc">This is an estimate from our posted prices, not a final quote. Final pricing can change after we confirm venue details like load-in, stairs or long carries. Your quote and service agreement set the final price.</p>';
    h += '<div class="qcta"><a class="btn" href="book.html#estimate" id="q-go">Book this</a><button type="button" class="btn ghost" id="q-copy">Copy my details</button></div><p class="qsub" id="q-copied" aria-live="polite"></p>'
      + '<p class="qhelp">Booking sends your details to us. We check your date and send your invoice and service agreement. Nothing is charged until you approve the invoice and both of us sign the agreement.</p>';
    out.innerHTML = h;
    $('q-bar-total').textContent = money(r.total); $('q-bar-go').textContent = 'Review & book';
    last = { q: q, r: r, t: t };
    $('q-copy').onclick = copy;
    $('q-go').onclick = function () { try { sessionStorage.setItem('dj1203-estimate', summary()); } catch (e) {} };
  }
  // Date check against booked dates (dates only, no client details).
  var booked = null;
  function loadBooked() {
    if (root.DJ_BOOKED) { booked = root.DJ_BOOKED; return; }
    if (!root.fetch) return;
    fetch('assets/booked-dates.json', { cache: 'no-store' }).then(function (r) { return r.ok ? r.json() : null; })
      .then(function (j) { if (j && j.updated) { booked = j; renderAvail($('q-date').value); } }).catch(function () {});
  }
  function renderAvail(d) {
    var el = $('q-avail'); if (!el) return;
    if (!d) { el.className = 'qavail'; el.textContent = ''; return; }
    if (d < todayStr()) { el.className = 'qavail'; el.textContent = ''; return; }
    if (!booked) { el.className = 'qavail'; el.textContent = 'We\u2019ll confirm this date as soon as you send it.'; return; }
    if (booked.dates.indexOf(d) >= 0) { el.className = 'qavail no'; el.textContent = 'That date is already booked. Call or text (219) 608-4119 and we\u2019ll see what we can do.'; }
    else { el.className = 'qavail ok'; el.textContent = 'Good news, that date is open right now. Dates are first come, first served until the retainer is paid.'; }
  }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function summary() {
    if (!last) return '';
    var q = last.q, r = last.r;
    var s = ['DJ1203 estimate from the website', 'Event: ' + last.t.name, 'Date: ' + (q.date || 'not picked yet'), 'Time: ' + timeLabel(q.start) + ' to ' + timeLabel(q.end),
      'Venue: ' + (townSel.value === 'other' ? q.miles + ' miles from South Bend' : townSel.options[townSel.selectedIndex].text),
      'Stairs: ' + q.stairs + ' flight(s), carry from unloading: ' + carrySel.options[carrySel.selectedIndex].text, ''];
    r.lines.forEach(function (l) { s.push(l.label + ': ' + (l.travel && !l.amt ? 'Free' : money(l.amt))); });
    s.push('Estimated total: ' + money(r.total));
    return s.join('\n');
  }
  function copy() {
    var txt = summary(), done = function () { $('q-copied').textContent = 'Copied. Paste it into the notes on the booking form.'; };
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(txt).then(done, fallback); else fallback();
    function fallback() { var ta = document.createElement('textarea'); ta.value = txt; document.body.appendChild(ta); ta.select(); try { document.execCommand('copy'); done(); } catch (e) { $('q-copied').textContent = 'Copy didn\u2019t work here. Your details are on screen.'; } ta.remove(); }
  }
  var moreBtn = $('q-more-btn'), more = $('q-more');
  function moreCount() {
    var n = 0;
    if (+$('q-stairs').value > 0) n++; if (carrySel.value !== 'none') n++;
    if (+$('q-pa').value > 0) n++; if (+$('q-sub').value > 0) n++; if (+$('q-heads').value > 0) n++;
    if ($('q-totems').value !== 'none') n++; if ($('q-tent').checked) n++;
    if ($('q-cer').checked && !$('ceremony-row').hidden) n++;
    return n;
  }
  function renderMore() {
    var open = !more.hidden, n = moreCount();
    moreBtn.setAttribute('aria-expanded', open ? 'true' : 'false');
    moreBtn.classList.toggle('on', open);
    $('q-more-label').textContent = (open ? 'Hide extras' : 'Customize more') + (n ? ' (' + n + ' added)' : '');
  }
  $('q-bar-go').onclick = function (e) { if (!last) return; e.preventDefault(); $('q-out').scrollIntoView({ behavior: 'smooth', block: 'start' }); };
  moreBtn.onclick = function () { more.hidden = !more.hidden; renderMore(); };
  form.addEventListener('change', renderMore);
  typeSel.onchange = function () { renderPkgs(); renderEnd(); update(); };
  $('q-pkgs').onchange = function () { renderEnd(); update(); };
  $('q-start').onchange = function () { renderEnd(); update(); };
  form.addEventListener('input', update); form.addEventListener('change', update);
  form.onsubmit = function (e) { e.preventDefault(); };
  loadBooked();
  var pre = location.hash.slice(1); if (findType(pre)) typeSel.value = pre;
  renderPkgs(); renderEnd(); update();
})(this);
