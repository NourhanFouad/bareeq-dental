/* Bareeq Dental — shared behaviour for every page. */
(function () {
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var isEn = document.documentElement.lang === 'en';

  /* condensed sticky header */
  var hdr = document.querySelector('header.site');
  function onScroll() {
    if (!hdr) return;
    hdr.classList.toggle('stuck', window.scrollY > 8);
    var bar = document.getElementById('mbar');
    if (bar) bar.classList.toggle('show', window.scrollY > 320);
  }
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  /* mobile menu */
  var burger = document.getElementById('burger');
  var mmenu = document.getElementById('mmenu');
  if (burger && mmenu) {
    burger.addEventListener('click', function () {
      var open = mmenu.classList.toggle('open');
      burger.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    Array.prototype.forEach.call(mmenu.querySelectorAll('a'), function (a) {
      a.addEventListener('click', function () {
        mmenu.classList.remove('open');
        burger.setAttribute('aria-expanded', 'false');
      });
    });
  }

  /* reveals */
  var revealables = document.querySelectorAll('.reveal, .stagger');
  if ('IntersectionObserver' in window && !reduce) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); }
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.06 });
    Array.prototype.forEach.call(revealables, function (el) { io.observe(el); });
  } else {
    Array.prototype.forEach.call(revealables, function (el) { el.classList.add('in'); });
  }

  /* counters */
  var nums = document.querySelectorAll('[data-count]');
  function arabicDigits(s) {
    return String(s).replace(/[0-9]/g, function (d) { return '٠١٢٣٤٥٦٧٨٩'[+d]; });
  }
  function fmt(v, decimals) {
    var n = decimals ? v.toFixed(1) : Math.round(v).toLocaleString('en-US');
    return isEn ? n : arabicDigits(n);
  }
  function runCounter(el) {
    var target = parseFloat(el.getAttribute('data-count'));
    var suffix = el.getAttribute('data-suffix') || '';
    var decimals = (el.getAttribute('data-count').indexOf('.') > -1);
    var final = (el.getAttribute('data-final') || fmt(target, decimals)) + suffix;
    var done = false;
    function finish() { if (done) return; done = true; el.textContent = final; }
    if (reduce) { finish(); return; }
    var t0 = Date.now(), dur = 1300;
    var timer = setInterval(function () {
      var p = Math.min(1, (Date.now() - t0) / dur), eased = 1 - Math.pow(1 - p, 3);
      if (p >= 1) { clearInterval(timer); finish(); return; }
      el.textContent = fmt(target * eased, decimals) + suffix;
    }, 50);
    setTimeout(finish, dur + 250);
  }
  var nums = document.querySelectorAll('[data-count]');
  function arabicDigits(s) {
    return String(s).replace(/[0-9]/g, function (d) { return '٠١٢٣٤٥٦٧٨٩'[+d]; });
  }
  function fmt(v, decimals) {
    var n = decimals ? v.toFixed(1) : Math.round(v).toLocaleString('en-US');
    return isEn ? n : arabicDigits(n);
  }
  function runCounter(el) {
    var target = parseFloat(el.getAttribute('data-count'));
    var suffix = el.getAttribute('data-suffix') || '';
    var decimals = (el.getAttribute('data-count').indexOf('.') > -1);
    var final = el.getAttribute('data-final') || fmt(target, decimals);
    if (reduce) { el.textContent = final + suffix; return; }
    var start = performance.now(), dur = 1300;
    function step(t) {
      var p = Math.min(1, (t - start) / dur);
      var eased = 1 - Math.pow(1 - p, 3);
      el.textContent = (p < 1 ? fmt(target * eased, decimals) : final) + suffix;
      if (p < 1) requestAnimationFrame(step);
    }
    requestAnimationFrame(step);
  }
  if ('IntersectionObserver' in window) {
    var io2 = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { runCounter(en.target); io2.unobserve(en.target); }
      });
    }, { threshold: 0.4 });
    Array.prototype.forEach.call(nums, function (el) { io2.observe(el); });
  } else {
    Array.prototype.forEach.call(nums, function (el) { runCounter(el); });
  }

  /* lightbox */
  var lb = document.getElementById('lb');
  var lbimg = document.getElementById('lbimg');
  var lbcap = document.getElementById('lbcap');
  var figures = Array.prototype.slice.call(document.querySelectorAll('.gal figure[data-full]'));
  var idx = 0, lastFocus = null;
  function show(i) {
    if (!figures.length) return;
    idx = (i + figures.length) % figures.length;
    var f = figures[idx];
    lbimg.src = f.getAttribute('data-full');
    lbimg.alt = f.querySelector('img') ? f.querySelector('img').alt : '';
    lbcap.textContent = f.getAttribute('data-cap') || '';
    lb.classList.add('open');
    document.body.style.overflow = 'hidden';
  }
  function close() {
    lb.classList.remove('open');
    document.body.style.overflow = '';
    if (lastFocus) lastFocus.focus();
  }
  if (lb) {
    figures.forEach(function (f, i) {
      f.addEventListener('click', function () { lastFocus = f; show(i); });
      f.addEventListener('keydown', function (e) {
        if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); lastFocus = f; show(i); }
      });
    });
    document.getElementById('lbx').addEventListener('click', close);
    document.getElementById('lbp').addEventListener('click', function () { show(idx + 1); });
    document.getElementById('lbn').addEventListener('click', function () { show(idx - 1); });
    lb.addEventListener('click', function (e) { if (e.target === lb) close(); });
    document.addEventListener('keydown', function (e) {
      if (!lb.classList.contains('open')) return;
      if (e.key === 'Escape') close();
      if (e.key === 'ArrowRight') show(idx - 1);
      if (e.key === 'ArrowLeft') show(idx + 1);
    });
  }

  /* booking form: days, slots, WhatsApp */
  var dayrow = document.getElementById('dayrow');
  var slots = document.getElementById('slots');
  var form = document.getElementById('bookform');
  var DOW = isEn ? ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'] : ['حد', 'اتنين', 'تلات', 'أربع', 'خميس', 'جمعة', 'سبت'];
  var AR_D = ['٠١','٠٢','٠٣','٠٤','٠٥','٠٦','٠٧','٠٨','٠٩','١٠','١١','١٢','١٣','١٤','١٥','١٦','١٧','١٨','١٩','٢٠','٢١','٢٢','٢٣','٢٤','٢٥','٢٦','٢٧','٢٨','٢٩','٣٠','٣١'];
  var TIMES = ['١٠:٠٠ص', '١١:٣٠ص', '١:٠٠م', '٢:٣٠م', '٤:٠٠م', '٥:٣٠م', '٧:٠٠م'];
  var chosenDay = '', chosenTime = TIMES[1];

  if (dayrow) {
    var today = new Date(), added = 0, i = 0;
    while (added < 6 && i < 14) {
      var d = new Date(today.getFullYear(), today.getMonth(), today.getDate() + i);
      i++;
      if (d.getDay() === 5) continue; // Friday closed
      var dd = isEn ? String(d.getDate()) : AR_D[d.getDate() - 1];
      var label = DOW[d.getDay()];
      var b = document.createElement('button');
      b.type = 'button';
      b.className = 'day' + (added === 0 ? ' on' : '');
      b.setAttribute('data-day', label + ' ' + dd);
      b.innerHTML = '<b>' + dd + '</b>' + label;
      dayrow.appendChild(b);
      if (added === 0) chosenDay = b.getAttribute('data-day');
      added++;
    }
    dayrow.addEventListener('click', function (e) {
      var b = e.target.closest('.day');
      if (!b) return;
      Array.prototype.forEach.call(dayrow.querySelectorAll('.day'), function (x) { x.classList.remove('on'); });
      b.classList.add('on');
      chosenDay = b.getAttribute('data-day');
    });
  }
  if (slots) {
    TIMES.forEach(function (t, k) {
      var b = document.createElement('button');
      b.type = 'button';
      b.className = 'slot' + (k === 1 ? ' on' : '');
      b.textContent = t;
      if (k === 6) { b.classList.add('gone'); b.disabled = true; }
      slots.appendChild(b);
    });
    slots.addEventListener('click', function (e) {
      var b = e.target.closest('.slot');
      if (!b || b.classList.contains('gone')) return;
      Array.prototype.forEach.call(slots.querySelectorAll('.slot'), function (x) { x.classList.remove('on'); });
      b.classList.add('on');
      chosenTime = b.textContent;
    });
  }
  if (form) {
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var name = form.name.value.trim();
      var phone = form.phone.value.trim();
      if (name.length < 3 || phone.replace(/\D/g, '').length < 10) {
        var bad = name.length < 3 ? form.name : form.phone;
        bad.style.borderColor = '#c0392b';
        bad.focus();
        return;
      }
      var lines = [
        'حجز موعد في عيادة بريق',
        'الاسم: ' + name,
        'الموبايل: ' + phone,
        'الخدمة: ' + form.service.value,
        'اليوم: ' + chosenDay,
        'الساعة: ' + chosenTime
      ];
      if (form.notes.value.trim()) lines.push('ملاحظات: ' + form.notes.value.trim());
      window.open('https://wa.me/201000000000?text=' + encodeURIComponent(lines.join('\n')), '_blank', 'noopener');
      var btn = form.querySelector('button[type=submit]');
      btn.textContent = 'تم — كمّلي الإرسال في واتساب';
    });
  }

  /* today in the hours list */
  var rows = document.querySelectorAll('.hours .hrow');
  var map = { 6: 0, 0: 1, 1: 2, 2: 3, 3: 4, 4: 5 };
  var t = map[new Date().getDay()];
  if (t !== undefined && rows[t]) rows[t].classList.add('today');
})();
