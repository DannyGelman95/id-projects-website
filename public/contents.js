// Marks the section being read in the contents list beside the page.
{
  const links = [...document.querySelectorAll('.toc a')];
  const sections = links.map(a => document.querySelector(a.getAttribute('href')));
  // The last sections are too short to reach the top, so a clicked one stays marked until the reader scrolls.
  let clicked = -1;
  const mark = () => {
    let now = 0;
    sections.forEach((s, i) => { if (s.getBoundingClientRect().top < innerHeight * 0.4) now = i; });
    if (innerHeight + scrollY >= document.documentElement.scrollHeight - 4) now = sections.length - 1;
    if (clicked >= 0) now = clicked;
    links.forEach((a, i) => i === now ? a.setAttribute('aria-current', 'true') : a.removeAttribute('aria-current'));
  };
  links.forEach((a, i) => a.addEventListener('click', () => { clicked = i; mark(); }));
  for (const type of ['wheel', 'touchmove', 'keydown', 'pointerdown']) addEventListener(type, () => { clicked = -1; }, { passive: true });
  addEventListener('scroll', mark, { passive: true });
  mark();
}
