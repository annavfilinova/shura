// ===== Cookie consent =====
(function () {
  const BAR = document.getElementById('cookieBar');
  const MAP = document.getElementById('mapFrame');
  const NOTICE = document.getElementById('mapCookieNotice');
  const KEY = 'cookie_consent';

  function loadMap() {
    if (MAP && MAP.dataset.src) {
      MAP.src = MAP.dataset.src;
    }
    if (NOTICE) NOTICE.classList.add('is-hidden');
  }

  window.__acceptCookies = function () {
    localStorage.setItem(KEY, 'all');
    if (BAR) BAR.hidden = true;
    loadMap();
  };

  const saved = localStorage.getItem(KEY);
  if (saved === 'all') {
    loadMap();
  } else if (!saved && BAR) {
    BAR.hidden = false;
  }

  if (BAR) {
    document.getElementById('cookieAcceptAll').addEventListener('click', window.__acceptCookies);
    document.getElementById('cookieAcceptMin').addEventListener('click', () => {
      localStorage.setItem(KEY, 'minimal');
      BAR.hidden = true;
    });
  }
})();

// ===== Бургер-меню для мобилок =====
const burger = document.getElementById('burger');
const navMenu = document.getElementById('navMenu');
if (burger && navMenu) {
  burger.addEventListener('click', () => {
    navMenu.classList.toggle('is-open');
  });
  navMenu.querySelectorAll('a').forEach(link => {
    link.addEventListener('click', () => navMenu.classList.remove('is-open'));
  });
}

// ===== Фильтр портфолио =====
const filter = document.getElementById('filter');
const works = document.querySelectorAll('.work');
if (filter) {
  filter.addEventListener('click', e => {
    const btn = e.target.closest('.filter__btn');
    if (!btn) return;
    filter.querySelectorAll('.filter__btn').forEach(b => b.classList.remove('is-active'));
    btn.classList.add('is-active');
    const cat = btn.dataset.filter;
    works.forEach(w => {
      w.classList.toggle('is-hidden', cat !== 'all' && w.dataset.cat !== cat);
    });
  });
}

// ===== Flip-карточки услуг по тапу на мобильных =====
// Hover на десктопе работает чисто из CSS. На таче добавляем toggle по клику.
const isTouch = matchMedia('(hover: none)').matches;
if (isTouch) {
  document.querySelectorAll('.card').forEach(card => {
    card.addEventListener('click', e => {
      // Если кликнули по кнопке "Записаться" на back — не блокируем переход
      if (e.target.closest('.btn')) return;
      e.preventDefault();
      // Закрыть остальные
      document.querySelectorAll('.card.is-flipped').forEach(c => {
        if (c !== card) c.classList.remove('is-flipped');
      });
      card.classList.toggle('is-flipped');
    });
  });
}

// ===== Лёгкая параллакс-подсветка от курсора в hero =====
const hero = document.querySelector('.hero');
if (hero && !isTouch) {
  hero.addEventListener('mousemove', e => {
    const rect = hero.getBoundingClientRect();
    const x = ((e.clientX - rect.left) / rect.width) * 100;
    const y = ((e.clientY - rect.top) / rect.height) * 100;
    hero.style.setProperty('--mx', x + '%');
    hero.style.setProperty('--my', y + '%');
  });
}

// ===== Reveal-анимация на скролле =====
// Простая на IntersectionObserver — секции плавно появляются
const reveal = document.querySelectorAll('section, .marquee');
const io = new IntersectionObserver(entries => {
  entries.forEach(entry => {
    if (entry.isIntersecting) {
      entry.target.style.opacity = '1';
      entry.target.style.transform = 'translateY(0)';
      io.unobserve(entry.target);
    }
  });
}, { threshold: 0.08 });

reveal.forEach(el => {
  el.style.opacity = '0';
  el.style.transform = 'translateY(20px)';
  el.style.transition = 'opacity .8s ease, transform .8s ease';
  io.observe(el);
});

// Hero показываем сразу
const heroEl = document.querySelector('.hero');
if (heroEl) {
  heroEl.style.opacity = '1';
  heroEl.style.transform = 'none';
}

// ===== Прогресс-бар чтения =====
const progressBar = document.getElementById('readingProgress');
if (progressBar) {
  const updateProgress = () => {
    const h = document.documentElement;
    const scrolled = h.scrollTop;
    const max = h.scrollHeight - h.clientHeight;
    const pct = max > 0 ? (scrolled / max) * 100 : 0;
    progressBar.style.width = pct + '%';
  };
  window.addEventListener('scroll', updateProgress, { passive: true });
  updateProgress();
}

// ===== Кнопка «Наверх» =====
const toTopBtn = document.getElementById('toTop');
if (toTopBtn) {
  const toggleToTop = () => {
    if (window.scrollY > 600) toTopBtn.classList.add('is-visible');
    else toTopBtn.classList.remove('is-visible');
  };
  window.addEventListener('scroll', toggleToTop, { passive: true });
  toTopBtn.addEventListener('click', () => {
    window.scrollTo({ top: 0, behavior: 'smooth' });
  });
  toggleToTop();
}

// ===== Lightbox для портфолио =====
const lightbox = document.getElementById('lightbox');
if (lightbox) {
  const lbMedia = document.getElementById('lightboxMedia');
  const lbCaption = document.getElementById('lightboxCaption');
  const lbClose = document.getElementById('lightboxClose');
  const lbPrev = document.getElementById('lightboxPrev');
  const lbNext = document.getElementById('lightboxNext');

  const allWorks = Array.from(document.querySelectorAll('.work'));
  let currentIndex = 0;

  const renderWork = (index) => {
    const work = allWorks[index];
    if (!work) return;
    const img = work.querySelector('img');
    const placeholder = work.querySelector('.placeholder');
    const caption = work.querySelector('figcaption');
    lbMedia.innerHTML = '';
    if (img) {
      const big = document.createElement('img');
      big.src = img.dataset.full || img.src;
      big.alt = img.alt || '';
      lbMedia.appendChild(big);
    } else if (placeholder) {
      const clone = placeholder.cloneNode(true);
      clone.classList.add('placeholder--lightbox');
      lbMedia.appendChild(clone);
    }
    lbCaption.textContent = caption ? caption.textContent : '';
    currentIndex = index;
  };

  const openLightbox = (index) => {
    renderWork(index);
    lightbox.hidden = false;
    document.body.style.overflow = 'hidden';
    requestAnimationFrame(() => lightbox.classList.add('is-open'));
  };

  const closeLightbox = () => {
    lightbox.classList.remove('is-open');
    document.body.style.overflow = '';
    setTimeout(() => { lightbox.hidden = true; }, 250);
  };

  const next = () => renderWork((currentIndex + 1) % allWorks.length);
  const prev = () => renderWork((currentIndex - 1 + allWorks.length) % allWorks.length);

  allWorks.forEach((work, i) => {
    work.style.cursor = 'zoom-in';
    work.addEventListener('click', () => openLightbox(i));
  });

  lbClose.addEventListener('click', closeLightbox);
  lbNext.addEventListener('click', next);
  lbPrev.addEventListener('click', prev);
  lightbox.addEventListener('click', e => {
    if (e.target === lightbox) closeLightbox();
  });
  document.addEventListener('keydown', e => {
    if (lightbox.hidden) return;
    if (e.key === 'Escape') closeLightbox();
    if (e.key === 'ArrowRight') next();
    if (e.key === 'ArrowLeft') prev();
  });
}

// ===== Splash убираем после анимации =====
const splash = document.getElementById('splash');
if (splash) {
  setTimeout(() => splash.classList.add('is-done'), 2400);
}

// ===== Magnetic CTA buttons =====
const magneticBtns = document.querySelectorAll('.hero__ctas .btn--pink, .nav__cta, .book__ctas .btn--pink, .hr__ctas .btn--pink');
const reduceMotion = matchMedia('(prefers-reduced-motion: reduce)').matches;
if (!isTouch && !reduceMotion) {
  magneticBtns.forEach(btn => {
    btn.addEventListener('mousemove', e => {
      const r = btn.getBoundingClientRect();
      const x = e.clientX - r.left - r.width / 2;
      const y = e.clientY - r.top - r.height / 2;
      btn.style.transform = `translate(${x * 0.18}px, ${y * 0.25}px)`;
    });
    btn.addEventListener('mouseleave', () => {
      btn.style.transform = '';
    });
  });
}

// ===== Number counter (запускается, когда блок в зоне видимости) =====
const counters = document.querySelectorAll('.num__val');
if (counters.length) {
  const animateCount = (el) => {
    const target = parseInt(el.dataset.count, 10);
    const duration = 1400;
    const start = performance.now();
    const numWrap = el.closest('.num');
    if (numWrap) numWrap.classList.add('is-counting');
    const tick = (now) => {
      const t = Math.min((now - start) / duration, 1);
      const eased = 1 - Math.pow(1 - t, 3);
      el.textContent = Math.round(target * eased);
      if (t < 1) requestAnimationFrame(tick);
      else if (numWrap) setTimeout(() => numWrap.classList.remove('is-counting'), 300);
    };
    requestAnimationFrame(tick);
  };
  const counterIO = new IntersectionObserver(entries => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        animateCount(entry.target);
        counterIO.unobserve(entry.target);
      }
    });
  }, { threshold: 0.5 });
  counters.forEach(c => counterIO.observe(c));
}

// ===== Tilt 3D на работах портфолио =====
const tiltCards = document.querySelectorAll('.work');
if (!isTouch && !reduceMotion) {
  tiltCards.forEach(card => {
    card.addEventListener('mousemove', e => {
      const r = card.getBoundingClientRect();
      const x = (e.clientX - r.left) / r.width - 0.5;
      const y = (e.clientY - r.top) / r.height - 0.5;
      const rotY = x * 12;
      const rotX = -y * 12;
      card.style.transform = `perspective(800px) rotateX(${rotX}deg) rotateY(${rotY}deg) translateZ(8px)`;
    });
    card.addEventListener('mouseleave', () => {
      card.style.transform = '';
    });
  });
}

// ===== Glitch на «Характер» =====
const glitchEls = document.querySelectorAll('.glitch');
if (!reduceMotion && glitchEls.length) {
  const triggerGlitch = () => {
    glitchEls.forEach(el => {
      el.classList.add('is-glitching');
      setTimeout(() => el.classList.remove('is-glitching'), 600);
    });
    const next = 5000 + Math.random() * 4000;
    setTimeout(triggerGlitch, next);
  };
  setTimeout(triggerGlitch, 5000);
}

// ===== Stagger reveal сетки услуг =====
const staggerEls = document.querySelectorAll('.stagger');
if (staggerEls.length) {
  const staggerIO = new IntersectionObserver(entries => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        entry.target.classList.add('is-revealed');
        staggerIO.unobserve(entry.target);
      }
    });
  }, { threshold: 0.15 });
  staggerEls.forEach(el => staggerIO.observe(el));
}

// ===== Text Scramble на section titles =====
const scrambleChars = '!<>-_\\/[]{}—=+*^?#1234567890';
const scrambleEl = (el, finalText, duration = 600) => {
  const length = finalText.length;
  const start = performance.now();
  const tick = (now) => {
    const t = Math.min((now - start) / duration, 1);
    const revealed = Math.floor(t * length);
    let out = '';
    for (let i = 0; i < length; i++) {
      const code = finalText.charCodeAt(i);
      if (i < revealed) out += finalText[i];
      else if (code === 32 || code === 160) out += finalText[i];
      else out += scrambleChars[Math.floor(Math.random() * scrambleChars.length)];
    }
    el.textContent = out;
    if (t < 1) requestAnimationFrame(tick);
    else el.textContent = finalText;
  };
  requestAnimationFrame(tick);
};
const scrambleTargets = document.querySelectorAll('.section__title');
if (!reduceMotion && scrambleTargets.length) {
  const scrambleIO = new IntersectionObserver(entries => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        const original = entry.target.dataset.final || entry.target.textContent;
        entry.target.dataset.final = original;
        scrambleEl(entry.target, original);
        scrambleIO.unobserve(entry.target);
      }
    });
  }, { threshold: 0.6 });
  scrambleTargets.forEach(el => scrambleIO.observe(el));
}

// ===== Typewriter hero subtitle =====
const tw = document.getElementById('heroSub');
if (tw && !reduceMotion) {
  const html = tw.innerHTML;
  tw.innerHTML = '';
  tw.classList.add('is-typing');
  setTimeout(() => {
    let i = 0;
    let inTag = false;
    let visible = '';
    const total = html.length;
    const step = () => {
      if (i >= total) {
        tw.innerHTML = html;
        tw.classList.remove('is-typing');
        tw.classList.add('tw-done');
        return;
      }
      const ch = html[i];
      if (ch === '<') inTag = true;
      visible += ch;
      if (ch === '>') inTag = false;
      i++;
      tw.innerHTML = visible;
      const delay = inTag ? 0 : 22 + Math.random() * 30;
      setTimeout(step, delay);
    };
    step();
  }, 2700);
} else if (tw) {
  tw.classList.add('tw-done');
}

// ===== Кастомный курсор-бритва =====
const cursor = document.getElementById('cursor');
if (cursor && !isTouch && !reduceMotion) {
  document.body.classList.add('has-cursor');
  let mx = -100, my = -100;
  let cx = mx, cy = my;
  document.addEventListener('mousemove', e => {
    mx = e.clientX;
    my = e.clientY;
  });
  const lerp = () => {
    cx += (mx - cx) * 0.22;
    cy += (my - cy) * 0.22;
    cursor.style.transform = `translate3d(${cx}px, ${cy}px, 0) translate(-22%, -50%)`;
    requestAnimationFrame(lerp);
  };
  lerp();
  const hoverables = document.querySelectorAll('a, button, .work, .card, .faq__item summary, [role="button"]');
  hoverables.forEach(el => {
    el.addEventListener('mouseenter', () => document.body.classList.add('cursor-hover'));
    el.addEventListener('mouseleave', () => document.body.classList.remove('cursor-hover'));
  });
  document.addEventListener('mousedown', () => document.body.classList.add('cursor-press'));
  document.addEventListener('mouseup', () => document.body.classList.remove('cursor-press'));
  document.addEventListener('mouseleave', () => {
    cursor.style.opacity = '0';
  });
  document.addEventListener('mouseenter', () => {
    cursor.style.opacity = '1';
  });
}

// ===== Cursor reveal на портрете =====
const heroPhoto = document.getElementById('heroPhoto');
if (heroPhoto && !isTouch && !reduceMotion) {
  heroPhoto.addEventListener('mousemove', e => {
    const r = heroPhoto.getBoundingClientRect();
    const x = ((e.clientX - r.left) / r.width) * 100;
    const y = ((e.clientY - r.top) / r.height) * 100;
    heroPhoto.style.setProperty('--rx', x + '%');
    heroPhoto.style.setProperty('--ry', y + '%');
  });
}

