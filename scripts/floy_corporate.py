"""Shared masthead and homepage for the French finance publication."""
import re

HEADER = """<header class="fc-header"><div class="fc-bar">
<a class="fc-brand" href="/">Floy<span>.</span> Finance</a>
<nav aria-label="Navigation principale" class="fc-nav">
<a href="/#categories">Simulateurs</a><a href="/guides/">Guides</a><a href="/blog/">Le journal</a>
<a class="fc-contact" href="/contact/">Contact</a></nav>
<details class="fc-menu"><summary>Menu</summary><div class="fc-links">
<a href="/#categories">Tous les simulateurs</a><a href="/#tools">Rechercher un outil</a>
<a href="/financial-health/">Santé financière</a><a href="/guides/">Guides financiers</a>
<a href="/blog/">Le journal</a><a href="/methodology/">Méthodologie</a><a href="/contact/">Contact</a>
</div></details><button class="theme-toggle" type="button" aria-label="Changer de thème">☾</button>
</div></header>"""

HERO = """<section class="fc-hero"><div class="fc-inner fc-split">
<div><h1>Vos finances,<br>en toute clarté.</h1>
<p>Calculez votre budget, comparez vos options de crédit et préparez votre épargne avec nos simulateurs gratuits.</p>
<div class="fc-actions"><a href="#categories">Explorer les simulateurs</a><a href="/guides/">Consulter les guides</a></div></div>
<img src="/documents/bureau-finance.webp" width="960" height="640" fetchpriority="high" alt="Calculatrice et stylo posés sur un rapport financier.">
</div></section>
<section class="fc-start" aria-labelledby="fc-start-title"><div class="fc-inner">
<h2 id="fc-start-title">Que souhaitez-vous calculer ?</h2>
<div class="fc-grid">
<a href="/budget-planner/"><h3>Mon budget mensuel</h3><p>Répartissez vos revenus entre dépenses fixes, dépenses courantes et épargne.</p><strong>Établir mon budget →</strong></a>
<a href="/mortgage-calculator/"><h3>Mon crédit immobilier</h3><p>Estimez vos mensualités selon le montant emprunté, le taux et la durée du prêt.</p><strong>Simuler mon crédit →</strong></a>
<a href="/compound-interest-calculator/"><h3>Mon épargne à terme</h3><p>Projetez votre capital à partir de vos versements et d’une hypothèse de rendement.</p><strong>Projeter mon épargne →</strong></a>
</div></div></section>"""

def apply_layout(html, path):
    if 'class="ws-top"' not in html:
        return html
    html = re.sub(r'<aside\b[^>]*class="ws-sidebar"[^>]*>.*?</aside>', '', html, count=1, flags=re.S)
    html = re.sub(r'<header class="ws-top">.*?</header>', HEADER, html, count=1, flags=re.S)
    html = html.replace('data-theme="dark"', 'data-theme="light"', 1)
    html = html.replace('</head>', '<link rel="stylesheet" href="/floy-corporate.css?v=1"></head>', 1)
    if path == '/':
        html, count = re.subn(r'<div class="ws-intro">.*?(?=<section id="simulateurs-france")', HERO, html, count=1, flags=re.S)
        if count != 1:
            raise ValueError("Homepage layout anchor missing")
    return html
