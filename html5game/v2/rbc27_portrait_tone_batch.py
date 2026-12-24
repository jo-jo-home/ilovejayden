#!/usr/bin/env python3
"""RBC27: approximate game skin-tone codes from CFB Labs portrait images.

This script is designed to run on a machine with internet access, NOT inside
ChatGPT's offline file runtime. It processes the supplied roster and tone-audit
CSV files, preserving user-entered and visually reviewed codes by default.

It never derives player appearance from names, positions, or team affiliations;
only pixels from an individual player's publicly linked portrait can cause an
estimate to replace a placeholder. 0=dark, 1=medium, 2=light.

Install: python -m pip install requests beautifulsoup4 pillow
Run: python rbc27_portrait_tone_batch.py \
         --roster year1_rosters_SEC_BigTen_portrait_corrected.csv \
         --audit SEC_BigTen_tone_audit_portrait_corrected.csv
"""
import argparse
import csv
import io
import math
import re
import statistics
import time
import unicodedata
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from urllib.parse import urljoin

try:
    import requests
    from bs4 import BeautifulSoup
    from PIL import Image
except ImportError as exc:
    raise SystemExit("Install dependencies: pip install requests beautifulsoup4 pillow") from exc

BASE_URL = "https://www.cfblabs.com"
RAW_BASE = "https://raw.githubusercontent.com/TheFloridaMan7/rbc27/rbc27-sec-roster-research-2026/scratch/"
SOURCE_FILES = ["SEC_source_ratings.csv", "BIG10_source_ratings.csv"]
HEADERS = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/131.0.0.0 Safari/537.36"}
TEAM_SLUGS = {"Michigan St":"michigan-state", "Mississippi State":"mississippi-state", "Ole Miss":"ole-miss", "Texas A&M":"texas-a-m", "South Carolina":"south-carolina"}


def norm(s):
    s=unicodedata.normalize("NFKD",str(s)).encode("ascii","ignore").decode().lower()
    return re.sub(r"[^a-z0-9]", "", s)


def slug(s):
    s=unicodedata.normalize("NFKD",str(s)).encode("ascii","ignore").decode().lower()
    return re.sub(r"-+","-",re.sub(r"[^a-z0-9]+","-",s)).strip("-")


def get(url):
    for attempt in range(3):
        try:
            r=requests.get(url,timeout=18,headers=HEADERS)
            if r.ok:
                return r
            if r.status_code in (404,410):
                break
        except requests.RequestException:
            pass
        time.sleep(.5+attempt)
    return None


def load_source_links():
    links={}
    for fname in SOURCE_FILES:
        r=get(RAW_BASE+fname)
        if not r:
            print("Note: source inventory not reachable:",fname)
            continue
        reader=csv.DictReader(io.StringIO(r.text))
        for x in reader:
            person=x.get("Player","")
            person=re.sub(r"\s*#\s*(?:\d+|N/A)\s*$","",person)
            key=(x.get("Team",""),norm(person))
            if x.get("Source","").startswith("https://www.cfblabs.com/teams/"):
                links[key]=x["Source"]
    return links


def roster_link_candidates(team,cache):
    if team in cache:return cache[team]
    team_slug=TEAM_SLUGS.get(team,slug(team))
    r=get(f"{BASE_URL}/teams/{team_slug}")
    choices=[]
    if r:
        soup=BeautifulSoup(r.text,"html.parser")
        seen=set()
        for a in soup.find_all("a",href=True):
            h=urljoin(BASE_URL,a["href"])
            if not re.search(r"/teams/"+re.escape(team_slug)+r"/\d+-",h):continue
            if h in seen:continue
            seen.add(h)
            person_slug=h.rsplit("/",1)[-1].split("-",1)[-1]
            choices.append((norm(person_slug),h))
    cache[team]=choices
    return choices


def find_player_url(team,name,sources,team_cache):
    key=(team,norm(name))
    if key in sources:return sources[key]
    candidates=roster_link_candidates(team,team_cache)
    target=key[1]
    for normalized,url in candidates:
        if normalized==target:return url
    # Remove suffix only if it gives a unique unambiguous match.
    target0=re.sub(r"(jr|iii|ii|iv)$","",target)
    partial=[url for s,url in candidates if re.sub(r"(jr|iii|ii|iv)$","",s)==target0]
    return partial[0] if len(partial)==1 else ""


def extract_picture_url(profile_url):
    r=get(profile_url)
    if not r:return ""
    soup=BeautifulSoup(r.text,"html.parser")
    for img in soup.find_all("img"):
        for attr in ("src","data-src"):
            value=img.get(attr,"")
            if "CFB27/team_rosters/" in value or "/team_rosters/" in value:
                return urljoin(profile_url,value)
    # Some versions of the site store the image URL as Next.js JSON.
    m=re.search(r'https?:\\?/\\?/res\.cloudinary\.com[^"\s<>]+?/team_rosters/[^"\s<>]+?\.png',r.text)
    if m:return m.group().replace("\\/","/")
    return ""


def estimate_from_card(image_bytes):
    """Measure *rendered* face-region color. Deliberately approximate, not race."""
    image=Image.open(io.BytesIO(image_bytes)).convert("RGB")
    w,h=image.size
    if w<150 or h<150:return None,"image too small"

    # CFB Labs cards generally place the player's face right of the school logo.
    # This crop is deliberately above the jersey and below most of the hair.
    x0,x1=int(w*.575),int(w*.690)
    y0,y1=int(h*.274),int(h*.407)
    samples=[]
    for y in range(y0,y1):
        for x in range(x0,x1):
            red,green,blue=image.getpixel((x,y))
            y_luma=.299*red+.587*green+.114*blue
            cb=128-.168736*red-.331264*green+.5*blue
            cr=128+.5*red-.418688*green-.081312*blue
            if (45<=y_luma<=248 and 76<=cb<=137 and 125<=cr<=184
                    and red>green*.86 and red>=blue*.90):
                samples.append(y_luma)
    if len(samples)<28:return None,f"unreliable face sample ({len(samples)} pixels)"
    brightness=statistics.median(samples)
    # Three broad display buckets. These need review for portraits near the edges.
    code=0 if brightness<96 else (1 if brightness<148 else 2)
    lower=min(abs(brightness-96),abs(brightness-148))
    confidence="lower" if lower<13 or len(samples)<75 else "medium"
    return (str(code),round(brightness,1),len(samples),confidence),"ok"


def worker(a,link):
    picture=extract_picture_url(link)
    if not picture:return a,"","","NO PORTRAIT IN PROFILE"
    response=get(picture)
    if not response:return a,"",picture,"PORTRAIT DOWNLOAD FAILED"
    try:
        result,detail=estimate_from_card(response.content)
    except Exception as ex:
        result,detail=None,str(ex)
    if result is None:return a,"",picture,detail
    code,brightness,count,confidence=result
    return a,code,picture,f"AUTO_IMAGE_ESTIMATE; {confidence} confidence; face brightness {brightness}; pixels {count}"


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--roster",default="year1_rosters_SEC_BigTen_portrait_corrected.csv")
    ap.add_argument("--audit",default="SEC_BigTen_tone_audit_portrait_corrected.csv")
    ap.add_argument("--output",default="year1_rosters_SEC_BigTen_auto_estimated.csv")
    ap.add_argument("--audit-output",default="SEC_BigTen_tone_audit_after_auto.csv")
    ap.add_argument("--workers",type=int,default=6)
    args=ap.parse_args()
    roster=list(csv.DictReader(open(args.roster,newline="",encoding="utf-8-sig")))
    audit=list(csv.DictReader(open(args.audit,newline="",encoding="utf-8-sig")))
    rfields=list(roster[0]);afields=list(audit[0])
    assert len(roster)==4005,"Unexpected player count; check source file"
    sources=load_source_links()
    team_cache={}
    jobs=[]
    for a in audit:
        if a["Status"]!="FALLBACK":continue  # never overwrite manual work
        link=a["Source"] if a["Source"].startswith("https://www.cfblabs.com/teams/") else ""
        if not link:link=find_player_url(a["Team"],a["Player"],sources,team_cache)
        if link:jobs.append((a,link))
        else:a["Detail"]="No confidently matched player profile; existing value retained"
    print(f"Collected {len(jobs)} player profile links; downloading their portraits")
    updated={}
    with ThreadPoolExecutor(max_workers=min(12,max(1,args.workers))) as pool:
        futures=[pool.submit(worker,a,url) for a,url in jobs]
        for n,future in enumerate(as_completed(futures),1):
            a,code,picture,detail=future.result()
            if code:
                a["Tone"]=code
                a["Status"]="AUTO_IMAGE_ESTIMATE"
                a["Detail"]=detail
                a["Source"]=picture
                updated[(a["Team"],norm(a["Player"]))]=code
            else:
                a["Detail"]=detail+"; existing tone retained"
            if n%40==0 or n==len(jobs):
                print(f"Processed {n}/{len(jobs)}; image-based estimates: {len(updated)}",flush=True)
    for row in roster:
        key=(row["Team"],norm(row["First Name"]+" "+row["Last Name"]))
        if key in updated:row["Tone"]=updated[key]
    with open(args.output,"w",newline="",encoding="utf-8") as f:
        wr=csv.DictWriter(f,rfields);wr.writeheader();wr.writerows(roster)
    with open(args.audit_output,"w",newline="",encoding="utf-8") as f:
        wr=csv.DictWriter(f,afields);wr.writeheader();wr.writerows(audit)
    print(f"Updated {len(updated)} players using portraits; saved {args.output} and {args.audit_output}")
    print("Review entries marked 'lower confidence'; photo mapping is approximate.")

if __name__=="__main__":main()
