/* OnPoint Nexus — site behaviour (no dependencies) */
(function () {
  'use strict';
  var doc = document.documentElement;
  doc.classList.remove('no-js');
  var reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* ---------- Header: solid background after scrolling ---------- */
  var header = document.querySelector('.site-header');
  function onHeaderScroll() {
    if (header) header.classList.toggle('is-scrolled', window.scrollY > 24);
  }
  onHeaderScroll();
  window.addEventListener('scroll', onHeaderScroll, { passive: true });

  /* ---------- Mobile navigation ---------- */
  var toggle = document.querySelector('.nav-toggle');
  var mobileNav = document.getElementById('mobile-nav');
  if (toggle && mobileNav) {
    var openIcon = toggle.querySelector('[data-icon="open"]');
    var closeIcon = toggle.querySelector('[data-icon="close"]');
    var setOpen = function (open) {
      mobileNav.classList.toggle('is-open', open);
      header.classList.toggle('is-open', open);
      toggle.setAttribute('aria-expanded', String(open));
      toggle.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
      if (openIcon) openIcon.style.display = open ? 'none' : '';
      if (closeIcon) closeIcon.style.display = open ? '' : 'none';
    };
    toggle.addEventListener('click', function () { setOpen(!mobileNav.classList.contains('is-open')); });
    mobileNav.querySelectorAll('a').forEach(function (a) { a.addEventListener('click', function () { setOpen(false); }); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape') setOpen(false); });
  }

  /* ---------- Reveal on scroll ---------- */
  var revealEls = document.querySelectorAll('[data-reveal], [data-observe]');
  if (reduced || !('IntersectionObserver' in window)) {
    revealEls.forEach(function (el) { el.classList.add('is-in'); });
  } else {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) { e.target.classList.add('is-in'); io.unobserve(e.target); }
      });
    }, { threshold: 0.15, rootMargin: '0px 0px -60px 0px' });
    revealEls.forEach(function (el) { io.observe(el); });
  }

  /* ---------- Hero: pause SVG particle motion for reduced motion ---------- */
  var heroSvg = document.querySelector('.hero__art svg');
  if (heroSvg && reduced && heroSvg.pauseAnimations) heroSvg.pauseAnimations();

  /* ---------- Scroll scene: point → ScaleOS card → dotted canvas ---------- */
  var scene = document.querySelector('[data-scene]');
  if (scene) {
    if (reduced) {
      scene.classList.add('is-static');
    } else {
      var q = function (s) { return scene.querySelector(s); };
      var dark = q('.scene__dark'), core = q('.scene__core'), intro = q('.scene__intro'),
          light = q('.scene__light'), card = q('.scene__card'), copy = q('.scene__copy');
      var clamp = function (x) { return x < 0 ? 0 : x > 1 ? 1 : x; };
      var ease = function (x) { return 1 - Math.pow(1 - x, 3); };
      var ticking = false;
      var render = function () {
        ticking = false;
        var rect = scene.getBoundingClientRect();
        var total = scene.offsetHeight - window.innerHeight;
        var p = clamp(-rect.top / (total || 1));
        var wide = window.innerWidth > 960;
        var a = clamp(p / 0.34), b = clamp((p - 0.28) / 0.34), c = clamp((p - 0.66) / 0.3);

        intro.style.opacity = String(1 - clamp((p - 0.04) / 0.16));
        intro.style.transform = 'translateY(' + (-40 * clamp(p / 0.2)) + 'px)';
        dark.style.transform = 'scale(' + (1 + 5 * a * a) + ')';
        dark.style.opacity = String(1 - ease(c));
        core.style.transform = 'scale(' + (1 + 3 * a) + ')';
        core.style.opacity = String(1 - clamp((p - 0.3) / 0.2));

        var s = 0.12 + 0.88 * ease(b);
        var tx = 0, ty = 0;
        if (wide) { s -= 0.2 * ease(c); tx = -window.innerWidth * 0.2 * ease(c); }
        else { s -= 0.16 * ease(c); ty = -window.innerHeight * 0.17 * ease(c); }
        card.style.opacity = String(clamp(b * 2.5));
        card.style.transform = 'translate(' + tx + 'px,' + ty + 'px) scale(' + s + ')';

        light.style.opacity = String(ease(c));
        var cp = clamp((c - 0.45) / 0.55);
        copy.style.opacity = String(cp);
        copy.style.transform = (wide ? 'translateY(calc(-50% + ' : 'translateY(calc(0% + ') + (24 * (1 - cp)) + 'px))';
        copy.style.pointerEvents = cp > 0.8 ? 'auto' : 'none';
      };
      var onScroll = function () { if (!ticking) { ticking = true; window.requestAnimationFrame(render); } };
      window.addEventListener('scroll', onScroll, { passive: true });
      window.addEventListener('resize', onScroll);
      render();
    }
  }

  /* ---------- Work filters ---------- */
  var filterBar = document.querySelector('[data-filters]');
  if (filterBar) {
    var cards = document.querySelectorAll('[data-tags]');
    filterBar.addEventListener('click', function (e) {
      var btn = e.target.closest('button');
      if (!btn) return;
      var f = btn.getAttribute('data-filter');
      filterBar.querySelectorAll('button').forEach(function (b) { b.setAttribute('aria-pressed', String(b === btn)); });
      cards.forEach(function (c) {
        c.hidden = !(f === 'all' || c.getAttribute('data-tags').split(' ').indexOf(f) > -1);
      });
    });
  }

  /* ---------- ScaleOS timeline: highlight the phase in view ---------- */
  var tlLinks = document.querySelectorAll('.timeline-bar a');
  if (tlLinks.length && 'IntersectionObserver' in window) {
    var tio = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (!e.isIntersecting) return;
        tlLinks.forEach(function (l) { l.classList.toggle('is-active', l.getAttribute('href') === '#' + e.target.id); });
      });
    }, { rootMargin: '-45% 0px -50% 0px' });
    document.querySelectorAll('.phase[id]').forEach(function (el) { tio.observe(el); });
  }

  /* ---------- Contact form → HubSpot Forms API ---------- */
  var form = document.getElementById('contact-form');
  if (form) {
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var btn = form.querySelector('button[type="submit"]');
      var err = form.querySelector('.form__error');
      var name = form.elements.name.value.trim();
      var email = form.elements.email.value.trim();
      var message = form.elements.message.value.trim();
      if (!name || !email) { err.textContent = 'Please add your name and work email.'; err.hidden = false; return; }
      var parts = name.split(' ');
      var hutkCookie = document.cookie.split(';').map(function (c) { return c.trim(); }).filter(function (c) { return c.indexOf('hubspotutk=') === 0; })[0];
      var payload = {
        fields: [
          { objectTypeId: '0-1', name: 'firstname', value: parts[0] || name },
          { objectTypeId: '0-1', name: 'lastname', value: parts.slice(1).join(' ') },
          { objectTypeId: '0-1', name: 'email', value: email },
          { objectTypeId: '0-1', name: 'message', value: message }
        ],
        context: { pageUri: window.location.href, pageName: document.title }
      };
      if (hutkCookie) payload.context.hutk = hutkCookie.split('=')[1];
      var label = btn.innerHTML;
      btn.disabled = true; btn.textContent = 'Sending…'; err.hidden = true;
      fetch('https://api.hsforms.com/submissions/v3/integration/submit/245765410/a0ee8aab-9c6a-454e-a87d-b0284d2a958d', {
        method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(payload)
      }).then(function (r) {
        if (!r.ok) throw new Error('HTTP ' + r.status);
        form.innerHTML = '<div class="form__success" role="status"><p class="h3">Thanks, ' + (parts[0] || 'there').replace(/[<>&"]/g, '') + '. We\'ve got it.</p><p class="muted">We reply within one business day. Want to skip the wait? <a href="https://go.onpointnexus.com/schedule">Pick a time now</a>.</p></div>';
        if (window.gtag) window.gtag('event', 'generate_lead', { form: 'contact' });
      }).catch(function () {
        btn.disabled = false; btn.innerHTML = label;
        err.textContent = 'Something went wrong. Please email us at hello@onpointnexus.com.';
        err.hidden = false;
      });
    });
  }

  /* ---------- Footer year ---------- */
  var y = document.querySelector('[data-year]');
  if (y) y.textContent = String(new Date().getFullYear());
})();
