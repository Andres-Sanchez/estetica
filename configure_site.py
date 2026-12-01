#!/usr/bin/env python3
"""Configure absolute canonical/social metadata, sitemap and robots for a verified deployment URL."""
import sys,re,html
from pathlib import Path
from urllib.parse import urlparse
if len(sys.argv)!=2:
    raise SystemExit('Usage: python configure_site.py https://kalm.andressdev.com')
url=sys.argv[1].rstrip('/')
p=urlparse(url)
if p.scheme!='https' or not p.netloc or p.hostname.endswith(('.example','.invalid','.test')):
    raise SystemExit('Provide a real HTTPS production domain, not an example or placeholder.')
root=Path(__file__).parent
pages=['index.html','services.html','booking.html','privacy.html']
for page in pages:
    path=root/page; s=path.read_text(encoding='utf-8')
    s=re.sub(r'<link rel="canonical" href="[^"]*">','',s)
    s=re.sub(r'<meta property="og:url" content="[^"]*">','',s)
    s=re.sub(r'<meta property="og:image:secure_url" content="[^"]*">','',s)
    dest=url+'/' + ('' if page=='index.html' else page)
    block=f'<link rel="canonical" href="{html.escape(dest,quote=True)}"><meta property="og:url" content="{html.escape(dest,quote=True)}">'
    s=s.replace('</head>',block+'</head>')
    s=re.sub(r'(<meta property="og:image" content=")[^"]*(">)',lambda m:m.group(1)+url+'/assets/og-social.png'+m.group(2),s)
    s=re.sub(r'(<meta name="twitter:image" content=")[^"]*(">)',lambda m:m.group(1)+url+'/assets/og-social.png'+m.group(2),s)
    # refresh re-run works with a different domain too
    path.write_text(s,encoding='utf-8')
site_pages=['','services.html','privacy.html']
(root/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join('  <url><loc>'+html.escape(url+'/'+page)+'</loc></url>\n' for page in site_pages)+'</urlset>\n',encoding='utf-8')
(root/'robots.txt').write_text('User-agent: *\nAllow: /\nSitemap: '+url+'/sitemap.xml\n',encoding='utf-8')
print('Configured:',url,'— canonical, social URLs, sitemap and robots')
