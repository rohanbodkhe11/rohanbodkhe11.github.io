#!/usr/bin/env python3
"""Applies SEO / performance / accessibility edits to index.html in place.
Run from the folder containing index.html:  python3 apply_seo.py
A backup is saved as index.html.bak. Every edit is checked; the script stops
without writing anything if a pattern isn't found exactly as expected."""
import re, shutil, sys

src = open("index.html", encoding="utf-8").read()
html = src
errors = []

def sub(pattern, repl, count=1, flags=re.S, label=""):
    global html
    new, n = re.subn(pattern, lambda m: repl(m) if callable(repl) else repl, html, flags=flags)
    if n != count:
        errors.append(f"{label or pattern[:50]}: expected {count} match(es), found {n}")
    else:
        html = new

HEAD = r'''<title>Rohan Santosh Bodkhe | Electronics &amp; Computer Engineering Student</title>
    <meta name="description" content="Portfolio of Rohan Santosh Bodkhe, a B.Tech Electronics &amp; Computer Engineering student at MIT CSN with a minor in Cyber Security. Explore web development, AI and full-stack projects.">
    <meta name="author" content="Rohan Santosh Bodkhe">
    <meta name="robots" content="index, follow, max-image-preview:large">
    <meta name="theme-color" content="#0a0e17">
    <link rel="canonical" href="https://rohanbodkhe11.github.io/">

    <!-- Open Graph -->
    <meta property="og:type" content="profile">
    <meta property="og:site_name" content="Rohan Santosh Bodkhe">
    <meta property="og:title" content="Rohan Santosh Bodkhe | Electronics &amp; Computer Engineering Student">
    <meta property="og:description" content="Web development, AI and cyber security projects by an Electronics &amp; Computer Engineering student at MIT CSN.">
    <meta property="og:url" content="https://rohanbodkhe11.github.io/">
    <meta property="og:image" content="https://rohanbodkhe11.github.io/images/about-me.png">
    <meta property="og:image:alt" content="Portrait of Rohan Santosh Bodkhe">

    <!-- Twitter / X (square image, so the 'summary' card is used) -->
    <meta name="twitter:card" content="summary">
    <meta name="twitter:title" content="Rohan Santosh Bodkhe | Electronics &amp; Computer Engineering Student">
    <meta name="twitter:description" content="Web development, AI and cyber security projects by an Electronics &amp; Computer Engineering student at MIT CSN.">
    <meta name="twitter:image" content="https://rohanbodkhe11.github.io/images/about-me.png">

    <!-- Hero image: fetch early (LCP) -->
    <link rel="preload" as="image" href="images/about-me.png" fetchpriority="high">
    <link rel="preconnect" href="https://cdn.jsdelivr.net" crossorigin>
    <link rel="preconnect" href="https://cdnjs.cloudflare.com" crossorigin>

    <script type="application/ld+json">
    {
      "@context": "https://schema.org",
      "@graph": [
        {
          "@type": "WebSite",
          "@id": "https://rohanbodkhe11.github.io/#website",
          "url": "https://rohanbodkhe11.github.io/",
          "name": "Rohan Santosh Bodkhe",
          "inLanguage": "en",
          "publisher": { "@id": "https://rohanbodkhe11.github.io/#person" }
        },
        {
          "@type": "ProfilePage",
          "@id": "https://rohanbodkhe11.github.io/#profilepage",
          "url": "https://rohanbodkhe11.github.io/",
          "name": "Rohan Santosh Bodkhe | Electronics & Computer Engineering Student",
          "isPartOf": { "@id": "https://rohanbodkhe11.github.io/#website" },
          "mainEntity": { "@id": "https://rohanbodkhe11.github.io/#person" }
        },
        {
          "@type": "Person",
          "@id": "https://rohanbodkhe11.github.io/#person",
          "name": "Rohan Santosh Bodkhe",
          "url": "https://rohanbodkhe11.github.io/",
          "image": "https://rohanbodkhe11.github.io/images/about-me.png",
          "jobTitle": "B.Tech Electronics & Computer Engineering Student",
          "affiliation": {
            "@type": "CollegeOrUniversity",
            "name": "Maharashtra Institute of Technology (MIT CSN)",
            "address": {
              "@type": "PostalAddress",
              "addressLocality": "Chhatrapati Sambhajinagar",
              "addressRegion": "Maharashtra",
              "addressCountry": "IN"
            }
          },
          "knowsAbout": ["Software Development", "Web Development", "Artificial Intelligence", "Machine Learning", "Cybersecurity", "Electronics and Computer Engineering"],
          "sameAs": ["https://github.com/rohanbodkhe11", "https://www.linkedin.com/in/rohanbodkhe"]
        }
      ]
    }
    </script>'''

# 1. Title + description + SEO head
sub(r'<title>.*?</title>\s*<meta name="description"\s+content="[^"]*">', HEAD, label="title/description")

# 2. CSS: skip link, focus, reduced motion
CSS = '''
        /* ===== Accessibility additions ===== */
        .skip-link {
            position: absolute; left: 16px; top: -60px; z-index: 2000;
            background: var(--primary); color: #031326; font-weight: 700;
            padding: 10px 18px; border-radius: var(--radius-pill);
        }
        .skip-link:focus { top: 12px; }
        a:focus-visible, button:focus-visible, .clay-input:focus-visible {
            outline: 3px solid var(--primary) !important;
            outline-offset: 3px;
        }
        .marquee-container:focus-visible { outline: 3px solid var(--primary); outline-offset: 2px; }
        .hero-profile-image { aspect-ratio: 1 / 1; }
        .project-img-box img { aspect-ratio: 324 / 200; }

        @media (prefers-reduced-motion: reduce) {
            html { scroll-behavior: auto; }
            *, *::before, *::after {
                animation-duration: 0.01ms !important;
                animation-iteration-count: 1 !important;
                transition-duration: 0.01ms !important;
            }
            .reveal-up { opacity: 1; transform: none; }
        }
    </style>'''
sub(r'\n\s*</style>', CSS, label="</style>")

# 3. Skip link, decorative backdrop, main landmark
sub(r'<body>', '<body>\n\n    <a class="skip-link" href="#main-content">Skip to main content</a>', label="body")
sub(r'<div class="ambient-canvas">', '<div class="ambient-canvas" aria-hidden="true">', label="ambient")
sub(r'(<!-- =+\s*HERO SECTION)', r'<main id="main-content">\n\n        \1', label="main open")
sub(r'(\s*<!-- =+\s*FOOTER)', r'\n        </main>\n\1', label="main close")

# 4. Navigation semantics
sub(r'<nav class="navbar navbar-expand-lg clay-navbar">', '<nav class="navbar navbar-expand-lg clay-navbar" aria-label="Primary">', label="nav")
sub(r'data-target="#mainNavbar"\s*aria-label="Toggle navigation"',
    'data-target="#mainNavbar" aria-controls="mainNavbar" aria-expanded="false" aria-label="Toggle navigation"', label="toggler")

# 5. Hero image: remove unrelated Unsplash fallback, add LCP attributes
sub(r'<img src="images/about-me\.png" alt="Rohan Santosh Bodkhe" class="hero-profile-image"\s*onerror="[^"]*">',
    '<img src="images/about-me.png" alt="Portrait of Rohan Santosh Bodkhe" class="hero-profile-image" width="340" height="340" fetchpriority="high" decoding="async">',
    label="hero image")

# 6. Project images: lazy, async, dimensions, better alt text
alts = {
 "Bachat Gat Management System": "Screenshot of the Bachat Gat Management System for self-help group accounts and loans",
 "Gurukrupa Lodge": "Screenshot of the Gurukrupa Lodging hospitality and room booking website",
 "AttendEase Management System": "Screenshot of the AttendEase attendance management dashboard",
 "Paryantan X": "Screenshot of the Paryantan-X AI travel itinerary planner",
}
for old, new in alts.items():
    sub(r'alt="%s"' % re.escape(old), 'alt="%s"' % new, label="alt " + old)
sub(r'(<img src="https://i\.ibb\.co/[^"]+")(\s+alt="[^"]*")',
    r'\1\2 width="324" height="200" loading="lazy" decoding="async"', count=4, label="project imgs")

# 7. Decorative placeholder icons
sub(r'<div class="project-placeholder">', '<div class="project-placeholder" aria-hidden="true">', count=4, label="placeholders")

# 8. Form labels bound to fields
fields = {"YOUR NAME": ("contact-name", "name"), "YOUR EMAIL": ("contact-email", "email"),
          "SUBJECT": ("contact-subject", "off"), "MESSAGE": ("contact-message", "off")}
def label_fix(m):
    text, tag = m.group(1), m.group(2)
    fid, ac = fields[text]
    return (f'<label for="{fid}" class="small text-muted font-weight-bold">{text}</label>\n'
            f'                                        <{tag} id="{fid}" autocomplete="{ac}"')
sub(r'<label class="small text-muted font-weight-bold">(YOUR NAME|YOUR EMAIL|SUBJECT|MESSAGE)</label>\s*<(input type="\w+"|textarea)(?= name=)',
    label_fix, count=4, label="form labels")

# 9. Decorative icons hidden from screen readers (buttons keep their text)
sub(r'<i class="fas fa-bars"></i>', '<i class="fas fa-bars" aria-hidden="true"></i>', label="bars icon")

# 10. Typing animation respects reduced motion
sub(r'(?<![\w.])type\(\);', "if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) { typingEl.textContent = words[0]; typingEl.style.animation = 'none'; } else { type(); }",
    label="typing call")

if errors:
    print("NOTHING WRITTEN. Problems:\n - " + "\n - ".join(errors)); sys.exit(1)
shutil.copy("index.html", "index.html.bak")
open("index.html", "w", encoding="utf-8").write(html)
print("Done. Backup saved as index.html.bak")
