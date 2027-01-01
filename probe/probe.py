import os,re,sys,time,json,urllib.parse,xml.etree.ElementTree as ET,html
sys.path.insert(0,'src')
import requests
from ci_tracker.collect import fetch_text, HEADERS
UA={"User-Agent":"Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36","Accept-Language":"en-GB,en;q=0.9"}
out=[]
def log(*a): out.append(' '.join(str(x) for x in a)); print(*a,flush=True)
def rss(url,params,h):
    r=requests.get(url,params=params,headers=h,timeout=30); 
    items=list(ET.fromstring(r.content).iter('item')); return r.status_code,[(html.unescape(i.findtext('title','')),i.findtext('link',''),i.findtext('pubDate','')) for i in items]
for q in ['Infosys NHS Business Services Authority workforce contract','Infosys Topaz Fabric launch','Tech Mahindra HPE agentic AI partnership','Cognizant illumifin acquisition','TCS Agfa transformation']:
    log('\n##',q)
    for n,u,p in [('bingweb','https://www.bing.com/search',{'q':q,'format':'rss'}),('bingnews','https://www.bing.com/news/search',{'q':q,'format':'rss'}),('gnews','https://news.google.com/rss/search',{'q':q,'hl':'en-IN','gl':'IN','ceid':'IN:en'}),]:
        try:
            s,it=rss(u,p,HEADERS); log('-',n,s,len(it)); [log('   ',t[:80],'|',urllib.parse.parse_qs(urllib.parse.urlparse(l).query).get('url',[l])[0][:110],'|',d) for t,l,d in it[:5]]
        except Exception as e: log('-',n,'ERR',str(e)[:150])
    try:
        r=requests.get('https://html.duckduckgo.com/html/',params={'q':q},headers=UA,timeout=30); L=re.findall(r'class="result__a" href="([^"]+)"',r.text); log('- ddg',r.status_code,len(L),L[:3])
    except Exception as e: log('- ddg ERR',str(e)[:100])
    time.sleep(2)
log('\n## pages')
for u in ['https://www.infosys.com/newsroom/press-releases/2025/deliver-new-workforce-management-solution.html','https://www.infosys.com/newsroom/press-releases/2025/launching-topaz-fabric.html','https://www.tcs.com/who-we-are/newsroom','https://www.hcltech.com/press-releases','https://news.cognizant.com/','https://www.techmahindra.com/insights/press-releases/','https://www.wipro.com/newsroom/press-releases/','https://newsroom.accenture.com/','https://www.capgemini.com/news/press-releases/','https://www.prnewswire.com/news-releases/launching-today-infosys-topaz-fabric--composable-stack-of-ai-agents-services-and-models-to-accelerate-value-from-enterprise-ai-investments-302602324.html','https://finance.yahoo.com/news/wipro-wit-bets-ai-agents-121704684.html','https://www.thehindubusinessline.com/','https://www.business-standard.com/']:
    for n,h in (('bot',HEADERS),('browser',UA)):
        try:
            r=requests.get(u,headers=h,timeout=25); d=re.findall(r'(?:datePublished"\s*:\s*"|article:published_time"\s+content="|name="(?:publish-?date|date)"\s+content=")([^"]+)',r.text)[:2]
            log(n,r.status_code,len(r.text),d,u[:95])
        except Exception as e: log(n,'ERR',str(e)[:80],u[:80])
log('\n## models')
k=os.environ['GEMINI_API_KEY']
r=requests.get('https://generativelanguage.googleapis.com/v1beta/models',params={'key':k,'pageSize':200},timeout=30)
log([m['name'].split('/')[-1] for m in r.json().get('models',[]) if 'generateContent' in m.get('supportedGenerationMethods',[])])
open('probe/result.txt','w').write('\n'.join(out).replace(k,'***'))
