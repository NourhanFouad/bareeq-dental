(function () {
  var hdr = document.querySelector('header.site');
  var onScroll = function () {
    if (window.scrollY > 8) hdr.classList.add('stuck'); else hdr.classList.remove('stuck');
  };
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  var burger = document.getElementById('burger');
  var mmenu = document.getElementById('mmenu');
  if (burger && mmenu) {
    burger.addEventListener('click', function () {
      var open = mmenu.classList.toggle('open');
      burger.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    mmenu.querySelectorAll('a').forEach(function (a) {
      a.addEventListener('click', function () {
        mmenu.classList.remove('open');
        burger.setAttribute('aria-expanded', 'false');
      });
    });
  }

  var dayEl = document.querySelector('#dayrow .day.on');
  var slotEl = document.querySelector('#slots .slot.on');
  var day = dayEl ? dayEl.dataset.day : '';
  var slot = slotEl ? slotEl.textContent.trim() : '';
  var isEn = document.documentElement.lang === 'en';
  document.querySelectorAll('#dayrow .day').forEach(function (b) {
    b.addEventListener('click', function () {
      document.querySelectorAll('#dayrow .day').forEach(function (x) { x.classList.remove('on'); });
      b.classList.add('on');
      day = b.dataset.day;
      sync();
    });
  });
  document.querySelectorAll('#slots .slot').forEach(function (b) {
    if (b.classList.contains('gone')) return;
    b.addEventListener('click', function () {
      document.querySelectorAll('#slots .slot').forEach(function (x) { x.classList.remove('on'); });
      b.classList.add('on');
      slot = b.textContent.trim();
      sync();
    });
  });

  var when = document.getElementById('when');
  var notes = document.getElementById('notes');
  function sync() {
    if (when) {
      var opt = Array.prototype.find.call(when.options, function (o) { return o.text === day; });
      if (opt) when.value = opt.value;
    }
    if (notes && !notes.value) notes.placeholder = isEn
      ? 'e.g. ' + day + ' at ' + slot
      : 'مثال: عايزة أحجز ' + day + ' الساعة ' + slot;
  }

  var form = document.getElementById('bookform');
  if (form) {
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var name = form.name.value.trim();
      var phone = form.phone.value.trim();
      if (name.length < 3 || phone.replace(/\D/g, '').length < 10) {
        var bad = name.length < 3 ? form.name : form.phone;
        bad.style.outline = '2px solid #ff9c7a';
        bad.focus();
        return;
      }
      var lines = isEn ? [
        'Appointment request - Bareeq Dental',
        'Name: ' + name,
        'Phone: ' + phone,
        'Visit: ' + form.service.value,
        'Day: ' + form.when.value,
        'Time: ' + slot
      ] : [
        'حجز موعد في عيادة بريق',
        'الاسم: ' + name,
        'الموبايل: ' + phone,
        'الزيارة: ' + form.service.value,
        'اليوم: ' + form.when.value,
        'الساعة: ' + slot
      ];
      if (form.notes.value.trim()) lines.push((isEn ? 'Notes: ' : 'ملاحظات: ') + form.notes.value.trim());
      window.open('https://wa.me/201000000000?text=' + encodeURIComponent(lines.join('\n')), '_blank');
      var btn = form.querySelector('button[type=submit]');
      btn.textContent = isEn ? 'Done - finish sending in WhatsApp' : 'تم — كمّلي الإرسال في واتساب';
    });
  }

  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); }
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
    document.querySelectorAll('.reveal').forEach(function (el) { io.observe(el); });
  } else {
    document.querySelectorAll('.reveal').forEach(function (el) { el.classList.add('in'); });
  }

  var rows = document.querySelectorAll('.hours .hrow');
  var today = new Date().getDay(); // 0 = Sunday
  var map = { 6: 0, 0: 1, 1: 2, 2: 3, 3: 4, 4: 5, 5: 6 };
  if (rows[map[today]]) rows[map[today]].classList.add('today');
})();
