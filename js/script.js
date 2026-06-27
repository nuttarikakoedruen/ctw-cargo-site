/* =====================================================================
   CTW CARGO — shared interactions
   Vanilla JS, no dependencies. Progressive-enhancement friendly.
   ===================================================================== */
(function () {
  'use strict';

  document.addEventListener('DOMContentLoaded', function () {
    initMobileNav();
    initDropdowns();
    initModals();
    initTabs();
    initTrackingForm();
    initContactForm();
    initBackToTop();
    initPagination();
    setActiveNav();
  });

  /* ---- Mobile navigation toggle ---- */
  function initMobileNav() {
    var toggle = document.querySelector('.nav-toggle');
    var nav = document.querySelector('.main-nav');
    if (!toggle || !nav) return;
    toggle.addEventListener('click', function () {
      var open = nav.classList.toggle('is-open');
      toggle.classList.toggle('is-active', open);
      toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
      document.body.style.overflow = open ? 'hidden' : '';
    });
    // close on link click (mobile)
    nav.querySelectorAll('a').forEach(function (a) {
      a.addEventListener('click', function () {
        if (window.innerWidth <= 860 && !a.closest('.has-dropdown')) {
          nav.classList.remove('is-open');
          toggle.classList.remove('is-active');
          document.body.style.overflow = '';
        }
      });
    });
  }

  /* ---- Dropdown menus (click on mobile, hover on desktop via CSS) ---- */
  function initDropdowns() {
    document.querySelectorAll('.has-dropdown > .main-nav__link').forEach(function (link) {
      link.addEventListener('click', function (e) {
        if (window.innerWidth <= 860) {
          e.preventDefault();
          link.parentElement.classList.toggle('is-open');
        }
      });
    });
  }

  /* ---- Modals (QR add-friend popups, etc.) ---- */
  function initModals() {
    // open triggers: [data-modal-open="modalId"]
    document.querySelectorAll('[data-modal-open]').forEach(function (trigger) {
      trigger.addEventListener('click', function (e) {
        e.preventDefault();
        openModal(trigger.getAttribute('data-modal-open'));
      });
    });
    // close triggers
    document.querySelectorAll('.modal').forEach(function (modal) {
      modal.querySelectorAll('[data-modal-close], .modal__overlay').forEach(function (el) {
        el.addEventListener('click', function () { closeModal(modal); });
      });
    });
    // ESC to close
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape') {
        document.querySelectorAll('.modal.is-open').forEach(closeModal);
      }
    });
  }
  function openModal(id) {
    var modal = document.getElementById(id);
    if (!modal) return;
    modal.classList.add('is-open');
    modal.setAttribute('aria-hidden', 'false');
    document.body.style.overflow = 'hidden';
    var close = modal.querySelector('.modal__close');
    if (close) close.focus();
  }
  function closeModal(modal) {
    modal.classList.remove('is-open');
    modal.setAttribute('aria-hidden', 'true');
    document.body.style.overflow = '';
  }

  /* ---- Tabs (hero tabs + generic tablists) ---- */
  function initTabs() {
    document.querySelectorAll('[data-tabs]').forEach(function (group) {
      var buttons = group.querySelectorAll('[data-tab]');
      buttons.forEach(function (btn) {
        btn.addEventListener('click', function () {
          var target = btn.getAttribute('data-tab');
          buttons.forEach(function (b) {
            b.classList.toggle('is-active', b === btn);
            b.setAttribute('aria-selected', b === btn ? 'true' : 'false');
          });
          // panels are looked up within the nearest container that holds [data-tab-panel]
          var scope = group.getAttribute('data-tabs-scope')
            ? document.querySelector(group.getAttribute('data-tabs-scope'))
            : document;
          scope.querySelectorAll('[data-tab-panel]').forEach(function (panel) {
            panel.classList.toggle('is-active', panel.getAttribute('data-tab-panel') === target);
          });
        });
      });
    });
  }

  /* ---- Tracking form (home + tracking) ---- */
  function initTrackingForm() {
    document.querySelectorAll('[data-tracking-form]').forEach(function (form) {
      form.addEventListener('submit', function (e) {
        e.preventDefault();
        var input = form.querySelector('input');
        var val = (input && input.value || '').trim();
        var out = form.parentElement.querySelector('[data-tracking-result]');
        if (!val) {
          if (input) { input.focus(); }
          return;
        }
        if (out) {
          out.hidden = false;
          out.textContent = 'Searching status for tracking no. "' + val + '"…';
          // TODO: wire to real tracking API endpoint.
        }
      });
    });
  }

  /* ---- Contact form validation (client side) ---- */
  function initContactForm() {
    var form = document.querySelector('[data-contact-form]');
    if (!form) return;
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var ok = true;
      form.querySelectorAll('[required]').forEach(function (input) {
        var field = input.closest('.field');
        var valid = input.type === 'email'
          ? /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(input.value.trim())
          : input.value.trim() !== '';
        if (field) field.classList.toggle('field--error', !valid);
        if (!valid) ok = false;
      });
      var note = form.querySelector('[data-form-note]');
      if (ok && note) {
        form.reset();
        note.hidden = false;
        note.textContent = 'Thank you! Your message has been recorded. Our team will contact you shortly.';
        // TODO: POST to backend / email service.
      }
    });
  }

  /* ---- Back to top floating button ---- */
  function initBackToTop() {
    var btn = document.querySelector('.to-top');
    if (!btn) return;
    window.addEventListener('scroll', function () {
      btn.classList.toggle('is-visible', window.scrollY > 600);
    });
    btn.addEventListener('click', function () {
      window.scrollTo({ top: 0, behavior: 'smooth' });
    });
  }

  /* ---- Pagination (demo client-side highlight) ---- */
  function initPagination() {
    document.querySelectorAll('.pagination').forEach(function (pager) {
      pager.querySelectorAll('a[data-page]').forEach(function (a) {
        a.addEventListener('click', function (e) {
          e.preventDefault();
          pager.querySelectorAll('a, span').forEach(function (el) { el.classList.remove('is-active'); });
          a.classList.add('is-active');
          // TODO: load the corresponding page of results.
        });
      });
    });
  }

  /* ---- Mark current nav item active by URL ---- */
  function setActiveNav() {
    var path = location.pathname.split('/').pop() || 'index.html';
    document.querySelectorAll('.main-nav__item > .main-nav__link').forEach(function (link) {
      var href = link.getAttribute('href');
      if (href && href === path) {
        link.parentElement.classList.add('is-active');
      }
    });
  }
})();
