import re, sys

p = 'index.html'
s = open(p).read()

def cut(start_marker, end_marker):
    i = s.find(start_marker)
    j = s.find(end_marker)
    assert i >= 0 and j > i, (start_marker[:40], end_marker[:40], i, j)
    return i, j

# ---------- extract blocks ----------
body_start = s.find('<body>')
onc_i = s.find('<div class="pf-sec pf-rv" id="oncamera">')
reels_i = s.find('<div class="pf-sec pf-rv" id="reels">')
hero_i = s.find('<section class="pf-hero">')
hero_j = s.find('</section>', hero_i) + len('</section>')
about_i = s.find('<div class="pf-sec pf-rv" id="about">')
studio_i = s.find('<div class="pf-sec pf-rv" id="studio">')
quals_i = s.find('<div class="pf-sec pf-rv" id="quals">')
work_i = s.find('<div class="pf-sec pf-rv" id="work">')
cases_i = s.find('<div class="pf-sec pf-rv" id="cases">')
prop_i = s.find('<div class="pf-sec pf-rv" id="proposals">')
photo_i = s.find('<div class="pf-sec pf-rv" id="photography">')
tail_i = s.find('<section class="file-group" aria-labelledby=":R16:">')
main_end = s.find('</main>')
scripts = s[main_end:]

onc = s[onc_i:reels_i]
reels = s[reels_i:hero_i]
hero = s[hero_i:hero_j]
about = s[about_i:studio_i]
studio = s[studio_i:quals_i]
quals = s[quals_i:work_i]
work = s[work_i:cases_i]
cases = s[cases_i:prop_i]
props = s[prop_i:photo_i]
photo = s[photo_i:tail_i]
tail = s[tail_i:main_end]

# ---------- pieces reused ----------
# the four video cards + caption
vid_start = onc.find('<div class="pf-ownvids pf-rv">')
vids = onc[vid_start:]

# hero strip images
strip = re.search(r'<div class="pf-hero-strip pf-rv">.*?</div>', hero, re.S).group(0)

# studio facilities block (text + kit) and the two rails
st_text = studio[studio.find('<div class="pf-studio pf-rv">'):studio.find('<div class="pf-rv">')]
rails = studio[studio.find('<div class="pf-rv">'):]

# photography rail only (header/intro dropped, re-used inside production)
ph_wall = photo[photo.find('<div class="pf-wall pf-rv">'):]

# includes grid (services visuals)
inc = work[work.find('<div class="pf-includes pf-rv">'):]

# quals pills + the two notes
pills = re.search(r'<div class="pf-pills">.*?</div>', quals, re.S).group(0)
quals_paras = quals[quals.find('<p class="file-p">'):]

# case index
idx = re.search(r'<div class="pf-index pf-rv">.*?</div></div>', cases, re.S)
idx = idx.group(0) if idx else None
case_list = cases[cases.find('<section class="file-group"'):]

# contact block from tail
contact = tail[tail.find('<div id="contact">'):tail.find('</div></section>') + len('</div>')]

# ---------- status tags on the index ----------
def tag(name, label):
    global idx
    pat = re.compile(r'(<b>' + re.escape(name) + r'</b><span>[^<]*</span>)')
    idx = pat.sub(lambda m: m.group(1) + '<em class="pf-tag">' + label + '</em>', idx, count=1)

tag('Dr Menna Abdelhafez', 'Monthly project')
tag('NUBET', 'Completed project')
tag('Halawa Flowers', 'Work + proposal')
tag('Mai Abdelhafez Innovations', 'Strategy plan')
tag('Ahmed Faraag / InOut Studio', 'Strategy plan')
tag('Lucin Clinic', 'Strategy plan')
tag('Dr Ragda Adel', 'Shooting plan')
tag("Hamour&#x27;s Decor", 'Competitor study')
tag('Rouzita accessories', 'Competitor study')

# ---------- new head ----------
head_new = '''<!doctype html><html lang="en"><head>
<title>Donia Alaa | UGC Creator, Content Creator & Video Producer</title>
<meta name="description" content="Donia Alaa is a UGC creator, content creator and video producer. Authentic UGC, reels, content creation, video production and product photography, with social media strategy behind it.">
<meta property="og:type" content="website">
<meta property="og:url" content="https://donia-alaa-portfolio.vercel.app/">
<meta property="og:title" content="Donia Alaa | UGC Creator, Content Creator & Video Producer">
<meta property="og:description" content="Authentic UGC, reels, content creation, video production and product photography. Content that makes brands stand out.">
<meta property="og:image" content="https://donia-alaa-portfolio.vercel.app/og-cover.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="Donia Alaa | UGC Creator, Content Creator & Video Producer">
<meta name="twitter:description" content="Authentic UGC, reels, content creation, video production and product photography. Content that makes brands stand out.">
<meta name="twitter:image" content="https://donia-alaa-portfolio.vercel.app/og-cover.jpg">
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'''
old_head_end = s.find('<style')
s = head_new + s[old_head_end:]

# ---------- new css ----------
css = '''
.pf-hero2{padding:56px 0 8px}
.pf-hero2 .h-kicker{font-size:10.5px;letter-spacing:.26em;font-weight:700;color:#c03527;text-transform:uppercase;margin:0}
.pf-hero2 h1{font-size:clamp(44px,8.4vw,104px);line-height:.94;letter-spacing:-.035em;margin:16px 0 0;color:#172747;font-weight:800;text-transform:uppercase}
.pf-hero2 .h-lead{font-size:clamp(19px,2.5vw,29px);line-height:1.24;margin:20px 0 0;color:#172747;max-width:24ch;font-weight:600;letter-spacing:-.01em}
.pf-hero2 .h-sub{font-size:15px;line-height:1.7;margin:16px 0 0;color:var(--ds-ink-2);max-width:58ch}
.pf-hero2 .h-cta{display:flex;gap:10px;flex-wrap:wrap;margin:26px 0 4px}
.pf-btn{display:inline-flex;align-items:center;justify-content:center;min-height:46px;padding:0 22px;border-radius:999px;font-size:10.5px;letter-spacing:.16em;font-weight:700;text-decoration:none;text-transform:uppercase;transition:background .2s ease,border-color .2s ease,color .2s ease}
.pf-btn-solid{background:#172747;color:#fff}
.pf-btn-solid:hover{background:#0f1a36}
.pf-btn-ghost{border:1px solid rgba(23,39,71,.32);color:#172747}
.pf-btn-ghost:hover{border-color:#172747;background:rgba(23,39,71,.04)}
.pf-formats{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;margin:24px 0 0}
.pf-format{border:1px solid var(--ds-hairline);border-radius:14px;padding:15px 15px 13px;background:#fdfcfb;text-decoration:none;color:inherit;display:block}
.pf-format b{display:block;font-size:13px;color:#172747;line-height:1.3}
.pf-format span{display:block;font-size:11px;color:var(--ds-ink-2);margin-top:5px;line-height:1.45}
.pf-format.is-live{border-color:rgba(23,39,71,.3)}
.pf-format.is-live b:after{content:" →";color:#c03527}
.pf-format.is-open{background:repeating-linear-gradient(135deg,#fbf9f5,#fbf9f5 9px,#f5f1e8 9px,#f5f1e8 18px)}
.pf-format.is-open span{color:#8a8578}
.pf-cols{display:grid;grid-template-columns:1fr 1fr;gap:26px;margin:22px 0 0}
.pf-cols h3{font-size:11px;letter-spacing:.18em;text-transform:uppercase;color:#c03527;margin:0 0 10px;font-weight:700}
.pf-cols ul{margin:0;padding:0;list-style:none;display:grid;gap:7px}
.pf-cols li{font-size:14px;color:var(--ds-ink-2);line-height:1.5;padding-left:16px;position:relative}
.pf-cols li:before{content:"—";position:absolute;left:0;color:#c03527}
.pf-servlist{display:grid;grid-template-columns:1fr 1fr;gap:14px 30px;margin:20px 0 0}
.pf-serv{border-top:1px solid var(--ds-hairline);padding-top:11px}
.pf-serv b{display:block;font-size:13.5px;color:#172747}
.pf-serv span{display:block;font-size:12.5px;color:var(--ds-ink-2);margin-top:4px;line-height:1.5}
.pf-index em.pf-tag{display:inline-block;font-style:normal;font-size:9px;letter-spacing:.14em;text-transform:uppercase;font-weight:700;padding:3px 8px;border-radius:999px;border:1px solid rgba(23,39,71,.2);color:#172747;margin-top:7px}
.pf-cta-h{font-size:clamp(30px,5vw,54px);line-height:1.02;letter-spacing:-.03em;margin:6px 0 0;color:#172747;text-transform:uppercase;font-weight:800}
.pf-cta-sub{font-size:15px;line-height:1.7;color:var(--ds-ink-2);margin:16px 0 0;max-width:54ch}
@media(max-width:820px){.pf-formats{grid-template-columns:1fr 1fr}}
@media(max-width:700px){.pf-cols,.pf-servlist{grid-template-columns:1fr}.pf-hero2{padding:38px 0 6px}}
'''
k = s.rfind('</style>')
s = s[:k] + css + s[k:]

# ---------- new body ----------
def sec(id_, kicker, h2):
    return ('<div class="pf-sec pf-rv" id="%s"><span class="pf-dots">•••</span>'
            '<span class="pf-kicker">%s</span><h2>%s</h2></div>' % (id_, kicker, h2))

header = ('<header class="file-header"><h1 class="file-title">Donia Alaa</h1>'
          '<p class="file-fact">UGC Creator · Content Creator · Video Producer</p></header>')

nav = ('<nav class="pf-nav" aria-label="Sections"><b>DONIA ALAA</b><div>'
       '<a class="pf-navlink" href="#home">HOME</a>'
       '<a class="pf-navlink" href="#ugc">UGC</a>'
       '<a class="pf-navlink" href="#content">CONTENT CREATION</a>'
       '<a class="pf-navlink" href="#production">PRODUCTION</a>'
       '<a class="pf-navlink" href="#projects">PROJECTS</a>'
       '<a class="pf-navlink" href="#strategy">STRATEGY</a>'
       '<a class="pf-navlink" href="#about">ABOUT</a>'
       '<a class="pf-navlink" href="#contact">CONTACT</a></div></nav>')

hero2 = ('<section class="pf-hero2" id="home">'
         '<p class="h-kicker">UGC Creator · Content Creator · Video Producer</p>'
         '<h1>Donia Alaa</h1>'
         '<p class="h-lead">Creating Content That Makes Brands Stand Out.</p>'
         '<p class="h-sub">From authentic UGC videos to creative visual storytelling, I help brands showcase their products, communicate their identity, and connect with their audience through engaging content.</p>'
         '<div class="h-cta"><a class="pf-btn pf-btn-solid" href="#ugc">Explore my work</a>'
         '<a class="pf-btn pf-btn-ghost" href="#contact">Let\'s collaborate</a></div>'
         + strip +
         '<p class="pf-hero-foot"><span>Based in Egypt · Working with brands inside and outside Egypt · Open to GCC &amp; international remote work</span><span>Portfolio · 2026</span></p>'
         '</section>')

ugc = (sec('ugc', 'The work brands come to me for', 'UGC &amp; Brand Collaborations') +
       '<p class="file-p">Creating authentic, engaging, and visually compelling content that brings brands and products closer to their audience.</p>'
       + vids +
       '<div class="pf-formats">'
       '<a class="pf-format is-live" href="#ugc"><b>Talking to camera</b><span>Four of my own, above</span></a>'
       '<a class="pf-format is-live" href="#production"><b>Product showcase</b><span>Candle film in Production</span></a>'
       '<a class="pf-format is-live" href="#production"><b>Aesthetic product video</b><span>Candle stills and film</span></a>'
       '<a class="pf-format is-live" href="#content"><b>Promotional short-form</b><span>In the reels below</span></a>'
       '<div class="pf-format is-open"><b>Product demonstration</b><span>Space held for the first one</span></div>'
       '<div class="pf-format is-open"><b>Unboxing</b><span>Space held for the first one</span></div>'
       '<div class="pf-format is-open"><b>Voice-over</b><span>Space held for the first one</span></div>'
       '<div class="pf-format is-open"><b>Lifestyle UGC</b><span>Space held for the first one</span></div>'
       '</div>'
       '<p class="file-caption">Formats I work in · Filled slots link to the example · Open slots are held for the next shoots</p>')

content = (sec('content', 'Beyond UGC', 'Content Creation &amp; Creative Storytelling') +
           '<p class="file-p">Short-form video, reels and creative concepts across healthcare, retail, cars, flowers, candles, pets and personal-brand work. Each card opens the original video in Drive.</p>'
           + reels.replace('<div class="pf-sec pf-rv" id="reels"><span class="pf-dots">•••</span><span class="pf-kicker">Shot, edited and published by me</span><h2>REELS &amp; VIDEO</h2></div>', '')
                  .replace('<p class="file-p">Frames from original reels across healthcare, cars, real estate, retail, pets, candles, florists and personal-brand work. Each card opens the video in Drive.</p>', '')
                  .replace('<div class="pf-reels-band pf-rv">', '<div class="pf-reels-band pf-rv">', 1))

prod = (sec('production', 'Behind the camera', 'Production &amp; Visual Content') +
        '<p class="file-p">Shooting, lighting, camera, audio and editing, from the first idea to the finished cut. The studio, the sets and the kit are mine to work with, so production stays in-house.</p>'
        '<div class="pf-cols">'
        '<div><h3>Video production</h3><ul><li>Professional video shooting</li><li>Lighting and scene setup</li><li>Camera operation</li><li>Audio recording</li><li>Video editing and montage</li><li>Creative direction</li></ul></div>'
        '<div><h3>Photography</h3><ul><li>Product photography</li><li>Studio photography</li><li>Commercial photography</li><li>Creative visual compositions</li></ul></div>'
        '</div>'
        '<div class="pf-openblock"><h3 class="pf-subhead">Production facilities</h3>'
        '<p>A professional studio in Sheikh Zayed, Giza: a white cyclorama, around ten styled setups, and a full lighting, camera and audio kit. Product, portrait, podcast and Reel production all happen in one place, which keeps a project from concept to final cut under one roof.</p></div>'
        + st_text.replace('My own studio in Sheikh Zayed:', 'The studio in Sheikh Zayed:')
        + rails +
        '<p class="file-caption">Shot by me, across client sets: the white cyclorama, a clinic, a candle set and a flower shop · Swipe or use arrows · Tap to enlarge</p>'
        + ph_wall +
        '<p class="file-caption">Selected frames · Swipe or use arrows · Tap to enlarge</p>')

projects = (sec('projects', 'Selected projects &amp; client work', 'Client Work') +
            '<p class="file-p">Work across healthcare, candles, flowers, clinics, interiors, accessories and personal brands. Each entry says what it is: a completed project, a piece of work that carries a proposal, or a strategy, study or shooting plan.</p>'
            + (idx or '') + case_list)

strategy = (sec('strategy', 'Last, on purpose', 'Social Media Strategy &amp; Management') +
            '<p class="file-p">Combining creative content with strategic thinking to help brands build a consistent digital presence and communicate effectively with their audience.</p>'
            + pills + quals_paras + props)

about_new = (sec('about', 'About me', 'About') +
             '<div class="pf-who pf-who-full pf-rv"><div>'
             '<p>I&#x27;m Donia Alaa, a content creator and video producer. I work across UGC, short-form video, photography and creative direction, and I bring a marketing background to all of it: I read what a brand needs, find the idea, then shoot, edit and publish it myself.</p>'
             '<p>I&#x27;ve worked across healthcare, candles, flowers, clinics, interiors, accessories and personal brands, from a single Reel to a full monthly calendar. Most projects run end to end: the concept, the script, the shoot, the edit and the design that follows.</p>'
             '<p>Every piece of content gets a clear reason to exist.</p>'
             '<p><a class="pf-inline-link" href="https://lumexeda-studio.vercel.app/" target="_blank" rel="noopener noreferrer">Lumexeda</a> is my marketing and production studio. I work there as the content creator, and the client work below runs through it: strategy, scripting, shooting, editing and design.</p>'
             '<div class="pf-stats"><div><b>~10</b><span>styled studio setups</span></div><div><b>8+</b><span>industries covered</span></div><div><b>Own studio</b><span>white cyclorama · Sheikh Zayed</span></div></div>'
             '</div></div>')

services = (sec('services', 'What I can make for you', 'Services') +
            '<p class="file-p">A short list, no public prices. Tell me the brand and the platform and I will put the scope in writing.</p>'
            '<div class="pf-servlist">'
            '<div class="pf-serv"><b>UGC video creation</b><span>Authentic product and talking-to-camera videos built for a platform.</span></div>'
            '<div class="pf-serv"><b>Content creation</b><span>Ideas, hooks, scripts and posts that fit the brand and the calendar.</span></div>'
            '<div class="pf-serv"><b>Reels production</b><span>Concept, shoot and edit for short-form video.</span></div>'
            '<div class="pf-serv"><b>Product photography</b><span>Studio and set photography for products and collections.</span></div>'
            '<div class="pf-serv"><b>Video production</b><span>Shooting, lighting and audio for brand and commercial video.</span></div>'
            '<div class="pf-serv"><b>Video editing</b><span>Montage, captions, sound and pacing for the final cut.</span></div>'
            '<div class="pf-serv"><b>Creative direction</b><span>The look, the sets and the visual language of a shoot.</span></div>'
            '<div class="pf-serv"><b>Social media strategy</b><span>Positioning, pillars and a direction the content can follow.</span></div>'
            '<div class="pf-serv"><b>Social media management</b><span>Calendars, publishing and reporting on the month\'s work.</span></div>'
            '</div>'
            '<div class="pf-openblock"><h3 class="pf-subhead">What that looks like</h3></div>'
            + inc)

contact_new = (sec('contact', 'Let&#x27;s talk', '') +
               '<h2 class="pf-cta-h">Let&#x27;s Create Something Together.</h2>'
               '<p class="pf-cta-sub">Looking for a creative partner to bring your brand&#x27;s ideas to life? Let&#x27;s collaborate and create content worth watching.</p>'
               '<div class="pf-links" style="margin-top:22px">'
               '<a class="pf-btn pf-btn-solid" href="https://wa.me/201140859638" target="_blank" rel="noopener noreferrer">WhatsApp</a>'
               '<a class="pf-btn pf-btn-ghost" href="mailto:lumexeda@gmail.com">Email</a>'
               '<a class="pf-btn pf-btn-ghost" href="https://www.linkedin.com/in/donia-alaa-71b967449" target="_blank" rel="noopener noreferrer">LinkedIn</a>'
               '</div>'
               + contact)

footer = ('<footer class="file-closing">Donia Alaa · UGC, content creation and production · 2026. '
          'Client documents are shown as work samples. Proposals, calendars and target outcomes are not proof of implementation or achieved performance. '
          'Videos and external files open in Drive and may require access permission.</footer>')

new_body = ('<body><main dir="ltr" lang="en" class="file-card" data-width="fluid">'
            + header + nav + hero2 + ugc + content + prod + projects + strategy + about_new + services + contact_new + footer + '</main>')

# ---------- write ----------
head_end = s.find('<body>')
s = s[:head_end] + new_body + scripts
open(p, 'w').write(s)
print('written', len(s))
print('anchors:', [(a, s.count('id="%s"' % a)) for a in ['home', 'ugc', 'content', 'production', 'projects', 'strategy', 'about', 'services', 'contact']])
print('videos', s.count('<video'), 'imgs', s.count('<img'))
print('data uris', s.count('data:image'))
