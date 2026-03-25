from pathlib import Path
import json, textwrap, os

base = Path('/mnt/data/website')
(base / 'assets/css').mkdir(parents=True, exist_ok=True)
(base / 'assets/js').mkdir(parents=True, exist_ok=True)
(base / 'assets/images').mkdir(parents=True, exist_ok=True)

articles = [
    {
        "slug": "slow-web",
        "title": "Designing a slower, more intentional reading experience",
        "excerpt": "How whitespace, rhythm, and typographic restraint can turn a blog into a magazine-like experience.",
        "category": "Design",
        "label": "Featured Essay",
        "author": "Amina Rahman",
        "date": "March 18, 2026",
        "readTime": "7 min read",
        "image": "assets/images/feature-slow-web.svg",
        "heroKicker": "Editorial Systems",
        "quote": "Luxury on the web often comes from what you decide not to add.",
        "sections": [
            ["Why slower interfaces feel premium", "Most demo blogs race to show everything at once. A stronger editorial experience does the opposite: it creates pauses. Larger margins, fewer visual interruptions, and deliberate hierarchy give each story room to breathe. Readers perceive that calm as confidence."],
            ["Whitespace as structure", "Whitespace is not decoration. It acts like architecture, separating ideas without relying on borders everywhere. That makes sections feel softer and more refined while keeping the interface easy to scan on desktop and mobile."],
            ["Consistency matters more than variety", "If one page has a different navigation bar, another uses a different footer, and a third swaps button treatments, the product feels unfinished. Shared navigation, consistent spacing tokens, and repeated article card patterns create the feeling of a complete publication."],
            ["Mobile should keep the mood", "Responsiveness should preserve the editorial tone rather than simply stacking everything. Headlines can scale down, modules can collapse into a single column, and the hamburger menu can take over without losing the calm pacing of the layout."]
        ]
    },
    {
        "slug": "editor-notes",
        "title": "What editors notice first on a homepage",
        "excerpt": "From visual entry points to supporting stories, these are the details that make a landing page feel curated instead of crowded.",
        "category": "Editorial",
        "label": "Editor's Pick",
        "author": "Jonas Lee",
        "date": "March 12, 2026",
        "readTime": "5 min read",
        "image": "assets/images/feature-editors-notes.svg",
        "heroKicker": "Homepage Strategy",
        "quote": "A homepage is less about showing all content and more about choosing the first conversation.",
        "sections": [
            ["Start with the lead story", "An editorial homepage should feel like a front page. That means one story gets the strongest stage: a generous headline, a supporting dek, and an image that signals the mood of the issue."],
            ["Use contrast sparingly", "When every card shouts, none of them matter. Limit accent colors, reserve larger serif headlines for important modules, and let supporting stories step back through softer surfaces."],
            ["Curate the secondary lane", "Readers like choice, but they also appreciate guidance. A small collection of secondary stories—clearly grouped and consistently styled—helps people keep moving without feeling lost."],
            ["End with a clear next step", "The homepage should always give readers another way in: category exploration, newsletter signup, or an editor's picks section. Closure matters as much as the opening scene."]
        ]
    },
    {
        "slug": "future-of-tech-columns",
        "title": "The future of technology columns is more human",
        "excerpt": "Why the best tech coverage blends systems thinking with stories about people, work, and taste.",
        "category": "Technology",
        "label": "Technology",
        "author": "Sara Mahmud",
        "date": "March 10, 2026",
        "readTime": "6 min read",
        "image": "assets/images/feature-tech-columns.svg",
        "heroKicker": "Technology",
        "quote": "People return to technology journalism when it helps them feel oriented, not overwhelmed.",
        "sections": [
            ["Technology writing changed", "Readers no longer need blogs that merely repeat launch details. They need interpretation: what changed, why it matters, and how it may shape work, culture, or creativity."],
            ["Tone matters", "A warmer editorial voice can make technical subjects more accessible without losing rigor. Short explanatory sections, visual pull quotes, and grounded examples help readers stay engaged."],
            ["Category pages should still feel curated", "Even when a category page contains many stories, it should not turn into a plain archive. Use one featured lead, grouped supporting cards, and enough spacing to keep scanning comfortable."],
            ["Design supports comprehension", "Typography, contrast, and layout are not separate from the content. On long-form pages, they are how the content is understood. Better design increases trust."]
        ]
    },
    {
        "slug": "building-better-newsletters",
        "title": "Building a newsletter page readers actually want to use",
        "excerpt": "A subscription page can be persuasive without feeling pushy when the value proposition is clear and the form is simple.",
        "category": "Growth",
        "label": "Growth",
        "author": "Nadia Karim",
        "date": "March 7, 2026",
        "readTime": "4 min read",
        "image": "assets/images/feature-newsletter.svg",
        "heroKicker": "Newsletter",
        "quote": "The best subscription page answers one question quickly: what will I gain if I stay close to this publication?",
        "sections": [
            ["Lead with value", "Readers subscribe when they understand what they will receive—weekly essays, curated links, or exclusive notes from the editor. Benefits should appear before the form, not after it."],
            ["Keep the form quiet", "A short email field and one clear button are enough. Extra friction makes the interaction feel heavier than it needs to be, especially on mobile."],
            ["Trust signals help", "A calm privacy note, sample issue highlights, and references to cadence make a page feel more believable. Confidence comes from clarity, not hype."],
            ["Re-use the system", "Even a conversion page should feel part of the same website. The same header, footer, typography, and buttons preserve trust across the full journey."]
        ]
    },
    {
        "slug": "about-storytelling",
        "title": "How about pages can tell a better story",
        "excerpt": "Mission, values, and process become more memorable when arranged like an editorial feature instead of a corporate memo.",
        "category": "Brand",
        "label": "About",
        "author": "Farhan Islam",
        "date": "March 4, 2026",
        "readTime": "5 min read",
        "image": "assets/images/feature-about.svg",
        "heroKicker": "Brand Story",
        "quote": "People connect with why a publication exists before they memorize what it publishes.",
        "sections": [
            ["Open with a point of view", "An about page should begin with a clear reason for existing. That statement frames everything that follows and helps new readers understand the editorial lens."],
            ["Use structure, not clutter", "Timelines, values, and contributor principles are easier to absorb when each appears as a simple module with generous spacing and a consistent visual language."],
            ["Show the human process", "Readers trust publications more when they can see the workflow behind the stories—research, editing, iteration, and fact checking. That process can be described elegantly without overloading the page."],
            ["End with direction", "After the story is told, readers should know where to go next: read the latest work, subscribe, or contact the team."]
        ]
    },
    {
        "slug": "contact-pages-that-convert",
        "title": "Contact pages that feel open, not generic",
        "excerpt": "A good contact page balances warmth and clarity with just enough structure to guide the conversation.",
        "category": "Experience",
        "label": "Contact",
        "author": "Raisa Ahmed",
        "date": "February 28, 2026",
        "readTime": "4 min read",
        "image": "assets/images/feature-contact.svg",
        "heroKicker": "Contact Experience",
        "quote": "Good contact design makes it obvious what happens next.",
        "sections": [
            ["Reduce hesitation", "If contact pages feel too formal or too sparse, people hesitate. A short note about response time, a few topic categories, and a warm opening paragraph lower the barrier."],
            ["Design the form carefully", "Clear labels, comfortable touch targets, and proper spacing matter more than decoration. On smaller screens, the layout should collapse naturally without crowding the fields."],
            ["Offer alternate paths", "Not every visitor wants the same route. Alongside the form, include editorial email, collaboration notes, or social links so people can choose the appropriate channel."],
            ["Stay visually consistent", "The contact page should still feel like part of the publication. When the styling changes too sharply, trust drops. Consistency is part of usability."]
        ]
    }
]

site_js = f"""
const ARTICLES = {json.dumps(articles, ensure_ascii=False, indent=2)};

function getArticle(slug) {{
  return ARTICLES.find(article => article.slug === slug) || ARTICLES[0];
}}

function articleCard(article, options = {{}}) {{
  const compact = options.compact ? 'article-card compact' : 'article-card';
  return `
    <article class="${{compact}}">
      <a class="article-card__media" href="article.html?slug=${{article.slug}}" aria-label="Read ${{article.title}}">
        <img src="${{article.image}}" alt="${{article.title}} illustration" loading="lazy">
      </a>
      <div class="article-card__body">
        <div class="eyebrow-row">
          <span class="eyebrow">${{article.category}}</span>
          <span class="meta-dot"></span>
          <span class="card-meta">${{article.readTime}}</span>
        </div>
        <h3><a href="article.html?slug=${{article.slug}}">${{article.title}}</a></h3>
        <p>${{article.excerpt}}</p>
        <div class="card-footer">
          <span>${{article.author}}</span>
          <span>${{article.date}}</span>
        </div>
      </div>
    </article>
  `;
}}

function leadCard(article) {{
  return `
    <article class="lead-card">
      <div class="lead-card__content">
        <span class="eyebrow">${{article.label}}</span>
        <h2><a href="article.html?slug=${{article.slug}}">${{article.title}}</a></h2>
        <p>${{article.excerpt}}</p>
        <div class="card-footer">
          <span>${{article.author}}</span>
          <span>${{article.date}}</span>
        </div>
      </div>
      <a class="lead-card__media" href="article.html?slug=${{article.slug}}">
        <img src="${{article.image}}" alt="${{article.title}} illustration" loading="lazy">
      </a>
    </article>
  `;
}}

function setupMenu() {{
  const toggle = document.querySelector('[data-menu-toggle]');
  const nav = document.querySelector('[data-mobile-nav]');
  if (!toggle || !nav) return;

  const closeMenu = () => {{
    toggle.setAttribute('aria-expanded', 'false');
    nav.classList.remove('is-open');
    document.body.classList.remove('menu-open');
  }};

  toggle.addEventListener('click', () => {{
    const isOpen = toggle.getAttribute('aria-expanded') === 'true';
    toggle.setAttribute('aria-expanded', String(!isOpen));
    nav.classList.toggle('is-open');
    document.body.classList.toggle('menu-open');
  }});

  nav.querySelectorAll('a').forEach(link => link.addEventListener('click', closeMenu));
  window.addEventListener('resize', () => {{
    if (window.innerWidth > 900) closeMenu();
  }});
}}

function setActiveNav() {{
  const page = document.body.dataset.page;
  document.querySelectorAll('[data-nav-item]').forEach(link => {{
    if (link.dataset.navItem === page) {{
      link.classList.add('is-active');
      link.setAttribute('aria-current', 'page');
    }}
  }});
}}

function setYear() {{
  const year = document.querySelector('[data-year]');
  if (year) year.textContent = new Date().getFullYear();
}}

function initForms() {{
  document.querySelectorAll('[data-demo-form]').forEach(form => {{
    const feedback = form.querySelector('.form-feedback');
    form.addEventListener('submit', (event) => {{
      event.preventDefault();
      if (feedback) {{
        feedback.textContent = 'Thanks — this demo form is wired for front-end interaction only.';
      }}
      form.reset();
    }});
  }});
}}

function renderHome() {{
  const featured = document.querySelector('[data-home-featured]');
  const latest = document.querySelector('[data-home-latest]');
  if (featured) featured.innerHTML = leadCard(ARTICLES[0]);
  if (latest) latest.innerHTML = ARTICLES.slice(1, 4).map(article => articleCard(article, {{ compact: true }})).join('');
}}

function renderEditorsPicks() {{
  const target = document.querySelector('[data-editors-grid]');
  if (!target) return;
  target.innerHTML = ARTICLES.slice(0, 4).map(article => articleCard(article)).join('');
}}

function renderCategory() {{
  const target = document.querySelector('[data-category-grid]');
  const lead = document.querySelector('[data-category-lead]');
  if (!target || !lead) return;
  const technology = ARTICLES.filter(article => article.category === 'Technology');
  const rest = ARTICLES.filter(article => article.category !== 'Technology');
  lead.innerHTML = leadCard(technology[0] || ARTICLES[2]);
  target.innerHTML = rest.slice(0, 3).map(article => articleCard(article, {{ compact: true }})).join('');
}}

function renderBlogListing() {{
  const grid = document.querySelector('[data-blog-grid]');
  const searchInput = document.querySelector('[data-blog-search]');
  const chipContainer = document.querySelector('[data-chip-group]');
  if (!grid || !searchInput || !chipContainer) return;

  let activeCategory = 'All';
  const categories = ['All', ...new Set(ARTICLES.map(article => article.category))];
  chipContainer.innerHTML = categories.map(cat => `
    <button class="chip ${{cat === 'All' ? 'is-active' : ''}}" type="button" data-category="${{cat}}">${{cat}}</button>
  `).join('');

  function draw() {{
    const term = searchInput.value.trim().toLowerCase();
    const filtered = ARTICLES.filter(article => {{
      const matchesCategory = activeCategory === 'All' || article.category === activeCategory;
      const haystack = `${{article.title}} ${{article.excerpt}} ${{article.author}} ${{article.category}}`.toLowerCase();
      return matchesCategory && haystack.includes(term);
    }});

    grid.innerHTML = filtered.length
      ? filtered.map(article => articleCard(article)).join('')
      : '<div class="empty-state"><h3>No stories matched your search.</h3><p>Try another keyword or switch to a different category.</p></div>';
  }}

  chipContainer.addEventListener('click', (event) => {{
    const btn = event.target.closest('[data-category]');
    if (!btn) return;
    activeCategory = btn.dataset.category;
    chipContainer.querySelectorAll('.chip').forEach(chip => chip.classList.toggle('is-active', chip === btn));
    draw();
  }});

  searchInput.addEventListener('input', draw);
  draw();
}}

function renderArticlePage() {{
  const root = document.querySelector('[data-article-root]');
  if (!root) return;
  const params = new URLSearchParams(window.location.search);
  const article = getArticle(params.get('slug') || 'slow-web');
  document.title = `${{article.title}} | Quiet Journal`;
  root.innerHTML = `
    <section class="article-hero section">
      <div class="container article-hero__grid">
        <div>
          <span class="eyebrow">${{article.heroKicker}}</span>
          <h1>${{article.title}}</h1>
          <p class="article-dek">${{article.excerpt}}</p>
          <div class="article-meta">
            <span>${{article.author}}</span>
            <span>${{article.date}}</span>
            <span>${{article.readTime}}</span>
          </div>
        </div>
        <div class="article-hero__image">
          <img src="${{article.image}}" alt="${{article.title}} illustration">
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container article-layout">
        <article class="article-body surface-card">
          <p class="article-intro">${{article.sections[0][1]}}</p>
          <blockquote class="pull-quote">${{article.quote}}</blockquote>
          ${{article.sections.map(([heading, copy], index) => `
            <section class="article-section">
              <h2>${{heading}}</h2>
              <p>${{copy}}</p>
              ${{index === 1 ? '<p>That same principle applies across multi-page websites: shared navigation, predictable interactions, and a calm visual system let every page feel connected without flattening its individuality.</p>' : ''}}
            </section>
          `).join('')}}
        </article>

        <aside class="article-sidebar">
          <div class="surface-card sidebar-card">
            <span class="eyebrow">Continue reading</span>
            <div class="sidebar-stack">
              ${{ARTICLES.filter(item => item.slug !== article.slug).slice(0, 3).map(item => `
                <a class="sidebar-story" href="article.html?slug=${{item.slug}}">
                  <img src="${{item.image}}" alt="${{item.title}} illustration">
                  <span>${{item.title}}</span>
                </a>
              `).join('')}}
            </div>
          </div>
          <div class="surface-card sidebar-card accent-card">
            <span class="eyebrow">Newsletter</span>
            <h3>Weekly notes from the editorial desk.</h3>
            <p>Thoughtful essays, selected links, and the latest stories.</p>
            <a class="btn btn--dark" href="newsletter.html">Subscribe</a>
          </div>
        </aside>
      </div>
    </section>
  `;
}}

document.addEventListener('DOMContentLoaded', () => {{
  setupMenu();
  setActiveNav();
  setYear();
  initForms();
  renderHome();
  renderEditorsPicks();
  renderCategory();
  renderBlogListing();
  renderArticlePage();
}});
"""

styles_css = r'''
:root {
  --surface: #faf9f5;
  --surface-low: #f2f0ea;
  --surface-high: #e8e3d7;
  --paper: #ffffff;
  --ink: #23211d;
  --muted: #6a645b;
  --gold: #8a6a2f;
  --sage: #dfe4d4;
  --shadow: 0 24px 60px rgba(35, 33, 29, 0.07);
  --radius-sm: 10px;
  --radius-md: 20px;
  --radius-lg: 32px;
  --max-width: 1180px;
  --transition: 220ms ease;
}

*,
*::before,
*::after {
  box-sizing: border-box;
}

html {
  scroll-behavior: smooth;
}

body {
  margin: 0;
  font-family: "Manrope", system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
  background: var(--surface);
  color: var(--ink);
  line-height: 1.65;
}

body.menu-open {
  overflow: hidden;
}

a {
  color: inherit;
  text-decoration: none;
}

img {
  max-width: 100%;
  display: block;
}

button,
input,
textarea {
  font: inherit;
}

.container {
  width: min(calc(100% - 2rem), var(--max-width));
  margin-inline: auto;
}

.section {
  padding: 4.5rem 0;
}

.section--tight {
  padding-top: 2rem;
}

.page-title {
  font-family: "Newsreader", Georgia, serif;
  font-size: clamp(2.75rem, 6vw, 5rem);
  line-height: 0.95;
  letter-spacing: -0.03em;
  margin: 0 0 1rem;
}

.page-subtitle,
.article-dek,
.hero-copy p {
  font-size: 1.08rem;
  color: var(--muted);
  max-width: 62ch;
}

.display {
  font-family: "Newsreader", Georgia, serif;
  font-size: clamp(3rem, 7vw, 5.5rem);
  line-height: 0.92;
  letter-spacing: -0.04em;
  margin: 0 0 1.25rem;
}

h1, h2, h3, h4 {
  font-family: "Newsreader", Georgia, serif;
  font-weight: 500;
  line-height: 1.05;
  letter-spacing: -0.025em;
  margin: 0;
}

p {
  margin: 0;
}

.eyebrow,
.header__nav a,
.footer__eyebrow,
.chip,
.card-meta {
  text-transform: uppercase;
  letter-spacing: 0.14em;
  font-size: 0.74rem;
}

.eyebrow-row {
  display: flex;
  align-items: center;
  gap: 0.6rem;
  color: var(--muted);
}

.meta-dot {
  width: 4px;
  height: 4px;
  border-radius: 999px;
  background: rgba(35, 33, 29, 0.25);
}

.header {
  position: sticky;
  top: 0;
  z-index: 40;
  backdrop-filter: blur(14px);
  background: rgba(250, 249, 245, 0.84);
  border-bottom: 1px solid rgba(35, 33, 29, 0.08);
}

.header__inner {
  min-height: 5.25rem;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 1rem;
}

.brand {
  display: inline-flex;
  flex-direction: column;
  gap: 0.15rem;
}

.brand__name {
  font-family: "Newsreader", Georgia, serif;
  font-size: 1.7rem;
  letter-spacing: -0.03em;
}

.brand__tag {
  font-size: 0.74rem;
  text-transform: uppercase;
  letter-spacing: 0.14em;
  color: var(--muted);
}

.header__nav,
.mobile-nav {
  display: flex;
  align-items: center;
  gap: 1.35rem;
}

.header__nav a,
.mobile-nav a {
  color: var(--muted);
  transition: color var(--transition);
}

.header__nav a:hover,
.mobile-nav a:hover,
.header__nav a.is-active,
.mobile-nav a.is-active {
  color: var(--ink);
}

.header__actions {
  display: flex;
  align-items: center;
  gap: 0.85rem;
}

.menu-toggle {
  display: none;
  width: 48px;
  height: 48px;
  border-radius: 999px;
  border: 1px solid rgba(35, 33, 29, 0.12);
  background: rgba(255,255,255,0.85);
  padding: 0;
  cursor: pointer;
  align-items: center;
  justify-content: center;
}

.menu-toggle span,
.menu-toggle::before,
.menu-toggle::after {
  content: "";
  display: block;
  width: 18px;
  height: 2px;
  background: var(--ink);
  border-radius: 999px;
  transition: transform var(--transition), opacity var(--transition);
}

.menu-toggle {
  position: relative;
}

.menu-toggle span {
  position: absolute;
}

.menu-toggle::before {
  transform: translateY(-6px);
}

.menu-toggle::after {
  transform: translateY(6px);
}

.menu-toggle[aria-expanded="true"] span {
  opacity: 0;
}

.menu-toggle[aria-expanded="true"]::before {
  transform: rotate(45deg);
}

.menu-toggle[aria-expanded="true"]::after {
  transform: rotate(-45deg);
}

.mobile-nav-wrap {
  display: none;
}

.mobile-nav {
  display: none;
  flex-direction: column;
  align-items: flex-start;
  padding: 0 1rem 1rem;
  width: min(calc(100% - 2rem), var(--max-width));
  margin: 0 auto;
}

.mobile-nav.is-open {
  display: flex;
}

.btn {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 0.55rem;
  min-height: 48px;
  padding: 0.8rem 1.2rem;
  border-radius: 999px;
  border: 1px solid transparent;
  transition: transform var(--transition), background var(--transition), color var(--transition), border-color var(--transition);
}

.btn:hover {
  transform: translateY(-1px);
}

.btn--dark {
  background: linear-gradient(135deg, #2f3331, #4b4f4d);
  color: #fff;
}

.btn--light {
  background: rgba(255, 255, 255, 0.82);
  border-color: rgba(35, 33, 29, 0.12);
}

.btn--ghost {
  border-color: rgba(35, 33, 29, 0.14);
  color: var(--ink);
}

.hero {
  padding: 4rem 0 3rem;
}

.hero-grid,
.split-grid,
.about-grid,
.contact-grid,
.newsletter-grid,
.article-layout {
  display: grid;
  gap: 2rem;
}

.hero-grid {
  grid-template-columns: 1.35fr 0.95fr;
  align-items: center;
}

.hero-copy {
  max-width: 42rem;
}

.hero-actions {
  display: flex;
  flex-wrap: wrap;
  gap: 0.9rem;
  margin-top: 1.6rem;
}

.hero-kpis {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 1rem;
  margin-top: 2rem;
}

.kpi {
  padding: 1.1rem 1rem;
  background: rgba(255,255,255,0.8);
  border-radius: var(--radius-md);
  border: 1px solid rgba(35, 33, 29, 0.08);
}

.kpi strong {
  font-family: "Newsreader", Georgia, serif;
  font-size: 1.8rem;
  display: block;
}

.hero-visual,
.surface-card,
.feature-panel,
.side-note,
.list-shell,
.footer__newsletter,
.form-panel,
.info-panel,
.article-card,
.lead-card,
.empty-state,
.sidebar-card {
  background: rgba(255,255,255,0.78);
  border: 1px solid rgba(35, 33, 29, 0.08);
  box-shadow: var(--shadow);
}

.hero-visual,
.surface-card,
.feature-panel,
.side-note,
.list-shell,
.footer__newsletter,
.form-panel,
.info-panel,
.empty-state,
.sidebar-card {
  border-radius: var(--radius-lg);
}

.hero-visual {
  padding: 1rem;
}

.hero-visual img,
.feature-panel img,
.info-panel img {
  border-radius: calc(var(--radius-lg) - 8px);
}

.section-header {
  display: flex;
  justify-content: space-between;
  gap: 1.5rem;
  align-items: end;
  margin-bottom: 1.8rem;
}

.section-header h2,
.editorial-copy h2,
.feature-panel h2,
.info-panel h2 {
  font-size: clamp(2rem, 4vw, 3.2rem);
}

.section-header p,
.editorial-copy p,
.feature-panel p,
.info-panel p,
.contact-copy p,
.about-copy p {
  color: var(--muted);
}

.grid-3,
.grid-2,
.cards-grid,
.points-grid,
.footer__grid,
.blog-grid,
.editors-grid,
.category-grid {
  display: grid;
  gap: 1.4rem;
}

.grid-3,
.cards-grid,
.blog-grid,
.editors-grid {
  grid-template-columns: repeat(3, minmax(0, 1fr));
}

.grid-2,
.points-grid,
.category-grid {
  grid-template-columns: repeat(2, minmax(0, 1fr));
}

.list-shell {
  padding: 1.2rem;
}

.lead-card {
  display: grid;
  grid-template-columns: 1.1fr 0.9fr;
  gap: 1rem;
  border-radius: var(--radius-lg);
  overflow: hidden;
}

.lead-card__content {
  padding: 2rem;
  display: flex;
  flex-direction: column;
  justify-content: center;
  gap: 1rem;
}

.lead-card__content h2 {
  font-size: clamp(2.1rem, 4vw, 3.4rem);
}

.lead-card__media img {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.article-card {
  overflow: hidden;
  border-radius: 24px;
}

.article-card__media img {
  width: 100%;
  aspect-ratio: 4 / 3;
  object-fit: cover;
}

.article-card__body {
  padding: 1.3rem;
  display: grid;
  gap: 0.9rem;
}

.article-card h3 {
  font-size: 1.65rem;
}

.article-card p {
  color: var(--muted);
}

.article-card.compact h3 {
  font-size: 1.4rem;
}

.card-footer,
.article-meta {
  display: flex;
  gap: 0.9rem;
  flex-wrap: wrap;
  color: var(--muted);
  font-size: 0.93rem;
}

.feature-panel,
.info-panel,
.form-panel,
.footer__newsletter,
.side-note,
.sidebar-card,
.empty-state {
  padding: 1.6rem;
}

.side-note {
  background: linear-gradient(180deg, rgba(223,228,212,0.72), rgba(255,255,255,0.9));
}

.points-grid .surface-card,
.grid-3 .surface-card,
.grid-2 .surface-card {
  padding: 1.5rem;
  border-radius: var(--radius-lg);
}

.points-grid h3,
.grid-3 h3,
.grid-2 h3,
.side-note h3,
.sidebar-card h3 {
  font-size: 1.55rem;
  margin-bottom: 0.75rem;
}

.footer {
  padding: 4rem 0 2rem;
  background: var(--surface-low);
  margin-top: 4rem;
}

.footer__grid {
  grid-template-columns: 1.4fr 0.8fr 0.8fr;
  align-items: start;
}

.footer__newsletter form,
.newsletter-form,
.contact-form {
  display: grid;
  gap: 0.9rem;
}

.input,
.textarea,
.search-input {
  width: 100%;
  border-radius: 16px;
  border: 1px solid rgba(35, 33, 29, 0.12);
  background: rgba(255,255,255,0.86);
  min-height: 52px;
  padding: 0.9rem 1rem;
  color: var(--ink);
}

.textarea {
  min-height: 160px;
  resize: vertical;
}

.input:focus,
.textarea:focus,
.search-input:focus {
  outline: none;
  border-color: rgba(138, 106, 47, 0.45);
  box-shadow: 0 0 0 4px rgba(138, 106, 47, 0.08);
}

.form-feedback {
  min-height: 1.4rem;
  color: var(--gold);
  font-size: 0.92rem;
}

.footer-links {
  display: grid;
  gap: 0.75rem;
}

.footer-links a,
.footer-links span {
  color: var(--muted);
}

.footer-bar {
  padding-top: 1.5rem;
  margin-top: 2rem;
  border-top: 1px solid rgba(35, 33, 29, 0.08);
  display: flex;
  justify-content: space-between;
  gap: 1rem;
  flex-wrap: wrap;
  color: var(--muted);
  font-size: 0.92rem;
}

.blog-toolbar {
  display: grid;
  gap: 1rem;
  margin-bottom: 1.6rem;
}

.chip-group {
  display: flex;
  flex-wrap: wrap;
  gap: 0.75rem;
}

.chip {
  border: 1px solid rgba(35, 33, 29, 0.12);
  background: rgba(255,255,255,0.88);
  color: var(--muted);
  border-radius: 999px;
  min-height: 42px;
  padding: 0.65rem 0.95rem;
  cursor: pointer;
}

.chip.is-active {
  background: #2f3331;
  border-color: #2f3331;
  color: #fff;
}

.empty-state {
  grid-column: 1 / -1;
}

.page-hero {
  padding: 3.5rem 0 1rem;
}

.about-grid {
  grid-template-columns: 1.05fr 0.95fr;
  align-items: start;
}

.contact-grid,
.newsletter-grid,
.split-grid,
.article-layout {
  grid-template-columns: minmax(0, 1.1fr) minmax(320px, 0.75fr);
  align-items: start;
}

.article-hero {
  padding-top: 3.5rem;
}

.article-hero__grid {
  display: grid;
  gap: 2rem;
  grid-template-columns: 1.05fr 0.95fr;
  align-items: center;
}

.article-hero__image {
  padding: 1rem;
  border-radius: var(--radius-lg);
  background: rgba(255,255,255,0.78);
  border: 1px solid rgba(35, 33, 29, 0.08);
  box-shadow: var(--shadow);
}

.article-body {
  padding: 2rem;
}

.article-intro {
  font-size: 1.16rem;
  color: var(--muted);
}

.article-section {
  display: grid;
  gap: 0.85rem;
  margin-top: 2rem;
}

.article-section h2 {
  font-size: 2rem;
}

.pull-quote {
  margin: 2rem 0;
  padding: 1.2rem 1.4rem;
  border-left: 3px solid rgba(138, 106, 47, 0.8);
  background: rgba(223, 228, 212, 0.48);
  font-family: "Newsreader", Georgia, serif;
  font-size: 1.7rem;
  line-height: 1.2;
}

.article-sidebar {
  display: grid;
  gap: 1rem;
}

.sidebar-stack {
  display: grid;
  gap: 1rem;
}

.sidebar-story {
  display: grid;
  grid-template-columns: 88px 1fr;
  gap: 0.9rem;
  align-items: center;
}

.sidebar-story img {
  border-radius: 16px;
  aspect-ratio: 1 / 1;
  object-fit: cover;
}

.timeline {
  display: grid;
  gap: 1rem;
}

.timeline-item {
  display: grid;
  grid-template-columns: 90px 1fr;
  gap: 1rem;
  align-items: start;
}

.timeline-item strong {
  font-family: "Newsreader", Georgia, serif;
  font-size: 1.3rem;
}

.contact-list,
.bullet-list {
  display: grid;
  gap: 0.8rem;
  color: var(--muted);
}

.contact-list a {
  color: var(--ink);
}

.note {
  color: var(--muted);
  font-size: 0.95rem;
}

@media (max-width: 1100px) {
  .hero-grid,
  .lead-card,
  .footer__grid,
  .article-hero__grid,
  .about-grid,
  .contact-grid,
  .newsletter-grid,
  .split-grid,
  .article-layout {
    grid-template-columns: 1fr;
  }

  .grid-3,
  .cards-grid,
  .blog-grid,
  .editors-grid,
  .grid-2,
  .points-grid,
  .category-grid {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }
}

@media (max-width: 900px) {
  .header__nav,
  .header__actions .btn--ghost {
    display: none;
  }

  .menu-toggle,
  .mobile-nav-wrap {
    display: block;
  }

  .hero-kpis {
    grid-template-columns: 1fr;
  }

  .section {
    padding: 3.5rem 0;
  }
}

@media (max-width: 680px) {
  .grid-3,
  .cards-grid,
  .blog-grid,
  .editors-grid,
  .grid-2,
  .points-grid,
  .category-grid {
    grid-template-columns: 1fr;
  }

  .display {
    font-size: clamp(2.5rem, 12vw, 4rem);
  }

  .page-title {
    font-size: clamp(2.3rem, 11vw, 3.5rem);
  }

  .section-header {
    align-items: start;
    flex-direction: column;
  }

  .article-card h3,
  .lead-card__content h2,
  .article-section h2 {
    font-size: 1.85rem;
  }

  .footer-bar,
  .card-footer,
  .article-meta,
  .hero-actions {
    flex-direction: column;
    align-items: flex-start;
  }

  .container {
    width: min(calc(100% - 1.25rem), var(--max-width));
  }

  .hero,
  .page-hero,
  .article-hero {
    padding-top: 2.5rem;
  }

  .timeline-item,
  .sidebar-story {
    grid-template-columns: 1fr;
  }
}
'''

svg_defs = {
    'feature-slow-web.svg': ('#f4ead6', '#d7dfd0', 'Slow Web', 'Space is part of the story'),
    'feature-editors-notes.svg': ('#efe6dc', '#d8ddd4', 'Editor Notes', 'Curated front page thinking'),
    'feature-tech-columns.svg': ('#e3e9eb', '#d9dfcf', 'Technology', 'Systems, tools, people'),
    'feature-newsletter.svg': ('#f3e8e1', '#e6e8d8', 'Newsletter', 'A quiet weekly issue'),
    'feature-about.svg': ('#ece7dd', '#dfe6da', 'About', 'A publication with a point of view'),
    'feature-contact.svg': ('#e9ece7', '#efe2d8', 'Contact', 'Let us know what you are building'),
    'home-hero.svg': ('#efe6d8', '#d8e0d2', 'Quiet Journal', 'Editorial demos re-shaped into one system'),
    'newsletter-panel.svg': ('#efe7db', '#dbe3d8', 'Join the letter', 'Essays, references, weekly selections'),
    'about-panel.svg': ('#eee8de', '#dbe1d5', 'Our Story', 'Independent, calm, human-centered'),
    'contact-panel.svg': ('#ecebe4', '#efe1d5', 'Contact the desk', 'Editorial, partnerships, feedback'),
}

for name, (bg1, bg2, title, sub) in svg_defs.items():
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="900" viewBox="0 0 1200 900" fill="none">
  <defs>
    <linearGradient id="g" x1="0" y1="0" x2="1200" y2="900" gradientUnits="userSpaceOnUse">
      <stop stop-color="{bg1}"/>
      <stop offset="1" stop-color="{bg2}"/>
    </linearGradient>
  </defs>
  <rect width="1200" height="900" fill="url(#g)"/>
  <rect x="72" y="82" width="1056" height="736" rx="34" fill="rgba(255,255,255,0.56)"/>
  <rect x="124" y="144" width="430" height="534" rx="24" fill="rgba(255,255,255,0.72)"/>
  <rect x="594" y="144" width="482" height="156" rx="24" fill="rgba(255,255,255,0.68)"/>
  <rect x="594" y="336" width="220" height="342" rx="24" fill="#ffffff" fill-opacity="0.74"/>
  <rect x="856" y="336" width="220" height="342" rx="24" fill="#ffffff" fill-opacity="0.56"/>
  <path d="M160 198H514" stroke="#7D6A4A" stroke-opacity="0.35" stroke-width="2"/>
  <path d="M630 238H1018" stroke="#7D6A4A" stroke-opacity="0.28" stroke-width="2"/>
  <text x="160" y="286" fill="#2B2925" font-family="Georgia, Times New Roman, serif" font-size="82" letter-spacing="-2">{title}</text>
  <text x="160" y="350" fill="#5E584F" font-family="Arial, Helvetica, sans-serif" font-size="28" letter-spacing="2">{sub.upper()}</text>
  <text x="630" y="392" fill="#2B2925" font-family="Georgia, Times New Roman, serif" font-size="48" letter-spacing="-1">Editorial modules</text>
  <text x="630" y="448" fill="#5E584F" font-family="Arial, Helvetica, sans-serif" font-size="26">Shared navigation, thoughtful spacing, responsive structure.</text>
  <text x="640" y="760" fill="#6B665E" font-family="Arial, Helvetica, sans-serif" font-size="20" letter-spacing="4">QUIET JOURNAL</text>
</svg>'''
    (base / 'assets/images' / name).write_text(svg)


def page_template(title, page_id, content, description):
    nav = '''
      <header class="header">
        <div class="container header__inner">
          <a class="brand" href="index.html" aria-label="Quiet Journal home">
            <span class="brand__name">Quiet Journal</span>
            <span class="brand__tag">Editorial demo website</span>
          </a>

          <nav class="header__nav" aria-label="Primary navigation">
            <a href="index.html" data-nav-item="home">Home</a>
            <a href="blog.html" data-nav-item="blog">All stories</a>
            <a href="category.html" data-nav-item="category">Technology</a>
            <a href="editors-picks.html" data-nav-item="picks">Editor's picks</a>
            <a href="about.html" data-nav-item="about">About</a>
            <a href="contact.html" data-nav-item="contact">Contact</a>
          </nav>

          <div class="header__actions">
            <a class="btn btn--ghost" href="newsletter.html">Newsletter</a>
            <button class="menu-toggle" type="button" aria-label="Open menu" aria-expanded="false" data-menu-toggle>
              <span></span>
            </button>
          </div>
        </div>
        <div class="mobile-nav-wrap">
          <nav class="mobile-nav" data-mobile-nav aria-label="Mobile navigation">
            <a href="index.html" data-nav-item="home">Home</a>
            <a href="blog.html" data-nav-item="blog">All stories</a>
            <a href="category.html" data-nav-item="category">Technology</a>
            <a href="editors-picks.html" data-nav-item="picks">Editor's picks</a>
            <a href="newsletter.html" data-nav-item="newsletter">Newsletter</a>
            <a href="about.html" data-nav-item="about">About</a>
            <a href="contact.html" data-nav-item="contact">Contact</a>
          </nav>
        </div>
      </header>
    '''

    footer = '''
      <footer class="footer">
        <div class="container footer__grid">
          <div>
            <span class="footer__eyebrow eyebrow">Quiet Journal</span>
            <h2>One cohesive front-end demo, stitched into a complete editorial website.</h2>
            <p class="page-subtitle">Shared navigation, shared footer, consistent spacing, responsive layouts, and working links across all pages.</p>
          </div>

          <div class="footer-links">
            <span class="footer__eyebrow eyebrow">Explore</span>
            <a href="blog.html">All stories</a>
            <a href="editors-picks.html">Editor's picks</a>
            <a href="category.html">Technology</a>
            <a href="article.html?slug=slow-web">Detail page</a>
          </div>

          <div class="footer__newsletter">
            <span class="footer__eyebrow eyebrow">Stay close</span>
            <form class="newsletter-form" data-demo-form>
              <input class="input" type="email" placeholder="Email address" aria-label="Email address for newsletter">
              <button class="btn btn--dark" type="submit">Subscribe</button>
              <div class="form-feedback" aria-live="polite"></div>
            </form>
          </div>
        </div>
        <div class="container footer-bar">
          <span>© <span data-year></span> Quiet Journal. Demo front-end project.</span>
          <span>Built as a responsive multi-page editorial website.</span>
        </div>
      </footer>
    '''

    return f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="description" content="{description}">
  <title>{title}</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700&family=Newsreader:opsz,wght@6..72,400;6..72,500;6..72,600&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="assets/css/styles.css">
</head>
<body data-page="{page_id}">
  {nav}
  <main>
    {content}
  </main>
  {footer}
  <script src="assets/js/site.js"></script>
</body>
</html>
'''

index_content = '''
<section class="hero">
  <div class="container hero-grid">
    <div class="hero-copy">
      <span class="eyebrow">Refined editorial front-end</span>
      <h1 class="display">A calm, complete blog website built from disconnected page ideas.</h1>
      <p>The original archive did not include usable page HTML, so this demo project rebuilds the site into one unified system: shared header, shared footer, responsive sections, working mobile navigation, and connected detail pages.</p>
      <div class="hero-actions">
        <a class="btn btn--dark" href="blog.html">Browse stories</a>
        <a class="btn btn--light" href="article.html?slug=slow-web">Open detail page</a>
      </div>
      <div class="hero-kpis">
        <div class="kpi"><strong>8</strong><span>linked demo pages</span></div>
        <div class="kpi"><strong>100%</strong><span>responsive layout system</span></div>
        <div class="kpi"><strong>1</strong><span>shared navigation + footer</span></div>
      </div>
    </div>
    <div class="hero-visual">
      <img src="assets/images/home-hero.svg" alt="Abstract editorial homepage illustration">
    </div>
  </div>
</section>

<section class="section section--tight">
  <div class="container split-grid">
    <div>
      <div class="section-header">
        <div>
          <span class="eyebrow">Lead story</span>
          <h2>Start with a confident front page.</h2>
        </div>
      </div>
      <div data-home-featured></div>
    </div>
    <aside class="side-note">
      <span class="eyebrow">Why this rebuild works</span>
      <h3>Every page now belongs to the same publication.</h3>
      <p>Shared design tokens, reusable cards, one navigation pattern, one footer pattern, and mobile-first adjustments make the site feel intentional without flattening the personality of each page.</p>
    </aside>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="section-header">
      <div>
        <span class="eyebrow">Latest stories</span>
        <h2>Fresh reading across design, editorial, and growth.</h2>
      </div>
      <a class="btn btn--ghost" href="blog.html">View all</a>
    </div>
    <div class="category-grid" data-home-latest></div>
  </div>
</section>

<section class="section">
  <div class="container grid-3">
    <article class="surface-card">
      <span class="eyebrow">Consistent UI</span>
      <h3>One shared navbar and footer</h3>
      <p>No more page-to-page mismatch. The site now keeps the same masthead, call to action, and footer rhythm everywhere.</p>
    </article>
    <article class="surface-card">
      <span class="eyebrow">Responsive</span>
      <h3>Desktop, tablet, and mobile ready</h3>
      <p>Large editorial layouts collapse into a clear reading flow, while the hamburger menu handles smaller screens cleanly.</p>
    </article>
    <article class="surface-card">
      <span class="eyebrow">Linked pages</span>
      <h3>Detail pages and lists now work together</h3>
      <p>Cards, category sections, picks, and navigation all connect to the relevant pages so the demo feels complete.</p>
    </article>
  </div>
</section>
'''

blog_content = '''
<section class="page-hero">
  <div class="container">
    <span class="eyebrow">Archive</span>
    <h1 class="page-title">All stories</h1>
    <p class="page-subtitle">A unified listing page with shared styles, search, category chips, and links into the article detail experience.</p>
  </div>
</section>

<section class="section section--tight">
  <div class="container">
    <div class="blog-toolbar">
      <input class="search-input" type="search" placeholder="Search stories, topics, or authors" aria-label="Search stories" data-blog-search>
      <div class="chip-group" data-chip-group></div>
    </div>
    <div class="blog-grid" data-blog-grid></div>
  </div>
</section>
'''

category_content = '''
<section class="page-hero">
  <div class="container">
    <span class="eyebrow">Category page</span>
    <h1 class="page-title">Technology</h1>
    <p class="page-subtitle">A category landing page that keeps the same editorial system while spotlighting a specific theme.</p>
  </div>
</section>

<section class="section section--tight">
  <div class="container split-grid">
    <div data-category-lead></div>
    <div class="feature-panel">
      <span class="eyebrow">Category notes</span>
      <h2>Context first, noise second.</h2>
      <p>This page is designed to keep technology coverage human, readable, and clearly connected to the rest of the website.</p>
      <div class="bullet-list">
        <span>• Lead feature with stronger hierarchy</span>
        <span>• Supporting stories that stay visually lighter</span>
        <span>• Shared navigation, footer, and article links</span>
      </div>
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="section-header">
      <div>
        <span class="eyebrow">Related reads</span>
        <h2>Stories around the technology conversation.</h2>
      </div>
    </div>
    <div class="category-grid" data-category-grid></div>
  </div>
</section>
'''

picks_content = '''
<section class="page-hero">
  <div class="container">
    <span class="eyebrow">Curated reading</span>
    <h1 class="page-title">Editor's picks</h1>
    <p class="page-subtitle">A focused grid for the publication's strongest stories, now styled consistently with the rest of the demo site.</p>
  </div>
</section>

<section class="section section--tight">
  <div class="container editors-grid" data-editors-grid></div>
</section>

<section class="section">
  <div class="container grid-2">
    <div class="surface-card">
      <span class="eyebrow">Selection rule</span>
      <h3>Picked for point of view</h3>
      <p>These stories represent the tone of the publication: thoughtful, restrained, and easy to browse across any device size.</p>
    </div>
    <div class="surface-card">
      <span class="eyebrow">Navigation rule</span>
      <h3>Every card points somewhere useful</h3>
      <p>The page is not decorative only — all primary cards link into the article detail page with the right story loaded.</p>
    </div>
  </div>
</section>
'''

article_content = '<div data-article-root></div>'

newsletter_content = '''
<section class="page-hero">
  <div class="container">
    <span class="eyebrow">Newsletter subscription</span>
    <h1 class="page-title">A weekly letter for careful readers.</h1>
    <p class="page-subtitle">This page now shares the same design system as the rest of the website while keeping a focused conversion layout.</p>
  </div>
</section>

<section class="section section--tight">
  <div class="container newsletter-grid">
    <div class="form-panel">
      <span class="eyebrow">Subscribe</span>
      <h2>Thoughtful essays, selected links, and editor's notes.</h2>
      <p>Join the weekly issue for fresh reading recommendations and behind-the-scenes editorial notes.</p>
      <form class="newsletter-form" data-demo-form>
        <input class="input" type="text" placeholder="Your name" aria-label="Your name">
        <input class="input" type="email" placeholder="Email address" aria-label="Email address">
        <button class="btn btn--dark" type="submit">Join the newsletter</button>
        <div class="form-feedback" aria-live="polite"></div>
      </form>
      <p class="note">Demo form only — no real emails are sent.</p>
    </div>
    <div class="info-panel">
      <img src="assets/images/newsletter-panel.svg" alt="Newsletter abstract illustration">
      <div style="margin-top: 1.3rem; display:grid; gap:1rem;">
        <div>
          <span class="eyebrow">What arrives</span>
          <h2>One useful issue each week.</h2>
        </div>
        <div class="bullet-list">
          <span>• New essays and featured stories</span>
          <span>• Editor notes and curated references</span>
          <span>• Clean mobile-friendly reading format</span>
        </div>
      </div>
    </div>
  </div>
</section>
'''

about_content = '''
<section class="page-hero">
  <div class="container">
    <span class="eyebrow">About our story</span>
    <h1 class="page-title">A demo publication shaped like a thoughtful editorial studio.</h1>
    <p class="page-subtitle">The about page now feels connected to the homepage, archive, newsletter, and article detail pages without losing its narrative focus.</p>
  </div>
</section>

<section class="section section--tight">
  <div class="container about-grid">
    <div class="about-copy">
      <span class="eyebrow">Our point of view</span>
      <h2>We build calm reading experiences for stories that deserve room.</h2>
      <p>Quiet Journal is a fictional publication used for front-end demos. Its identity is simple: intentional typography, generous spacing, human-centered writing, and a refusal to make every module look the same.</p>
      <div class="points-grid" style="margin-top:1.5rem;">
        <div class="surface-card"><h3>Clarity</h3><p>Every layout decision should help the story read better.</p></div>
        <div class="surface-card"><h3>Consistency</h3><p>Pages should feel related without becoming repetitive.</p></div>
      </div>
    </div>
    <div class="info-panel">
      <img src="assets/images/about-panel.svg" alt="About abstract illustration">
    </div>
  </div>
</section>

<section class="section">
  <div class="container split-grid">
    <div class="surface-card" style="padding:1.8rem;">
      <span class="eyebrow">Timeline</span>
      <div class="timeline" style="margin-top:1rem;">
        <div class="timeline-item"><strong>2023</strong><div><h3>Concept drafted</h3><p>A collection of disconnected editorial page ideas started to form.</p></div></div>
        <div class="timeline-item"><strong>2024</strong><div><h3>Visual language refined</h3><p>Typography, whitespace, and tonal surfaces became the core design tools.</p></div></div>
        <div class="timeline-item"><strong>2026</strong><div><h3>Unified website demo</h3><p>The pages were rebuilt into one responsive front-end project with shared UI patterns.</p></div></div>
      </div>
    </div>
    <div class="side-note">
      <span class="eyebrow">Next steps</span>
      <h3>Where readers go from here.</h3>
      <p>Browse the archive, read the featured article, or subscribe to the newsletter to continue the demo journey.</p>
      <div class="hero-actions" style="margin-top:1.25rem;">
        <a class="btn btn--dark" href="blog.html">Read stories</a>
        <a class="btn btn--light" href="newsletter.html">Join newsletter</a>
      </div>
    </div>
  </div>
</section>
'''

contact_content = '''
<section class="page-hero">
  <div class="container">
    <span class="eyebrow">Contact us</span>
    <h1 class="page-title">Say hello to the editorial desk.</h1>
    <p class="page-subtitle">A warm contact page with a working demo form, clear alternate paths, and the same visual language as the rest of the site.</p>
  </div>
</section>

<section class="section section--tight">
  <div class="container contact-grid">
    <div class="form-panel">
      <span class="eyebrow">Send a note</span>
      <h2>Tell us what you are building.</h2>
      <form class="contact-form" data-demo-form>
        <input class="input" type="text" placeholder="Your name" aria-label="Your name">
        <input class="input" type="email" placeholder="Email address" aria-label="Email address">
        <input class="input" type="text" placeholder="Subject" aria-label="Subject">
        <textarea class="textarea" placeholder="Message" aria-label="Message"></textarea>
        <button class="btn btn--dark" type="submit">Send message</button>
        <div class="form-feedback" aria-live="polite"></div>
      </form>
    </div>
    <div class="info-panel">
      <img src="assets/images/contact-panel.svg" alt="Contact abstract illustration">
      <div style="margin-top:1.3rem; display:grid; gap:1rem;">
        <div>
          <span class="eyebrow">Direct paths</span>
          <h2>Use the route that fits.</h2>
        </div>
        <div class="contact-list">
          <span><strong>Email:</strong> <a href="mailto:hello@quietjournal.demo">hello@quietjournal.demo</a></span>
          <span><strong>Partnerships:</strong> <a href="mailto:partnerships@quietjournal.demo">partnerships@quietjournal.demo</a></span>
          <span><strong>Response time:</strong> within 2 business days</span>
        </div>
      </div>
    </div>
  </div>
</section>
'''

pages = {
    'index.html': ('Quiet Journal | Editorial Demo Website', 'home', index_content, 'Unified editorial homepage for the demo blog website.'),
    'blog.html': ('All Stories | Quiet Journal', 'blog', blog_content, 'Responsive blog listing page for the Quiet Journal demo website.'),
    'category.html': ('Technology | Quiet Journal', 'category', category_content, 'Technology category page for the Quiet Journal demo website.'),
    'editors-picks.html': ("Editor's Picks | Quiet Journal", 'picks', picks_content, 'Curated editor picks page for the Quiet Journal demo website.'),
    'article.html': ('Article | Quiet Journal', 'article', article_content, 'Article detail page for the Quiet Journal demo website.'),
    'newsletter.html': ('Newsletter | Quiet Journal', 'newsletter', newsletter_content, 'Newsletter subscription page for the Quiet Journal demo website.'),
    'about.html': ('About | Quiet Journal', 'about', about_content, 'About page for the Quiet Journal demo website.'),
    'contact.html': ('Contact | Quiet Journal', 'contact', contact_content, 'Contact page for the Quiet Journal demo website.'),
}

for filename, (title, page_id, content, desc) in pages.items():
    (base / filename).write_text(page_template(title, page_id, content, desc), encoding='utf-8')

(base / 'assets/js/site.js').write_text(textwrap.dedent(site_js).strip() + '\n', encoding='utf-8')
(base / 'assets/css/styles.css').write_text(textwrap.dedent(styles_css).strip() + '\n', encoding='utf-8')

readme = '''# Quiet Journal - unified demo website

This project is a complete static front-end demo built from the provided archive.

## Important note
The uploaded ZIP did **not** include usable HTML/CSS/JS source pages. It contained:
- page names
- several design-system markdown files
- placeholder `screen.png` files with the text `"<FIFE Image failed to fetch>"`

Because the original page code was not present, this project was rebuilt into a cohesive editorial website based on the page list and the design-system direction in the archive.

## Included pages
- `index.html`
- `blog.html`
- `category.html`
- `editors-picks.html`
- `article.html`
- `newsletter.html`
- `about.html`
- `contact.html`

## Features
- shared navbar and footer across the full site
- responsive desktop / tablet / mobile layouts
- working hamburger navigation
- linked article detail page using query-string slugs
- search + category filter on the blog listing page
- demo newsletter and contact forms
- no build step required

## Run locally
Open `index.html` directly in a browser, or serve the folder with a local static server.
'''
(base / 'README.md').write_text(readme, encoding='utf-8')

print('Website generated at', base)
