#!/usr/bin/env python3
"""Generate a 30-day Instagram content calendar for a small business.

No dependencies. Built for small teams who know their business but do not
yet have a posting system: give it a business type and city, get a month
of post ideas with hooks, formats and caption starters in English/Hinglish.
"""
import argparse
import csv
import io
import json
import sys

PILLARS = {
    "caterer": [
        ("Behind the scenes", "reel", "Subah 5 baje kitchen mein kya hota hai?"),
        ("Menu hero", "carousel", "Shaadi mein sabse zyada repeat hone wali dish"),
        ("Customer proof", "reel", "500 logo ki shaadi, ek bhi plate khaali nahi gayi"),
        ("Team intro", "photo", "Jo haath khana banate hain, unse miliye"),
        ("Offer/booking", "carousel", "Is season ki dates jaldi bhar rahi hain"),
        ("Education", "carousel", "Per-plate budget kaise decide karein?"),
    ],
    "salon": [
        ("Transformation", "reel", "Before/after: 45 minute mein farq dekho"),
        ("Service hero", "carousel", "Bridal package mein kya-kya milta hai"),
        ("Customer proof", "reel", "Client khud bol rahi hai, hum nahi"),
        ("Team intro", "photo", "Aapke stylist se miliye"),
        ("Offer/booking", "carousel", "Weekday slots par special price"),
        ("Education", "reel", "Ghar par baal kharab karne wali 3 galtiyan"),
    ],
    "preschool": [
        ("Classroom moment", "reel", "Aaj baccho ne khud se kya seekha"),
        ("Parent trust", "carousel", "Safety aur care: hum kya-kya follow karte hain"),
        ("Activity", "reel", "5 minute ki activity jo ghar par bhi ho sakti hai"),
        ("Teacher intro", "photo", "Baccho ki favourite teacher se miliye"),
        ("Admissions", "carousel", "Admissions open: visit book karein"),
        ("Education", "carousel", "School-ready hone ke 5 signs"),
    ],
    "retail": [
        ("Product hero", "reel", "Yeh product sabse zyada kyun bikta hai"),
        ("New arrival", "carousel", "Naya stock aaya hai, pehle aap dekho"),
        ("Customer proof", "reel", "Regular customer ki pasand"),
        ("Shop story", "photo", "Humari dukaan ki kahani"),
        ("Offer", "carousel", "Is hafte ka combo offer"),
        ("Education", "reel", "Khareedne se pehle yeh 3 cheez check karo"),
    ],
    "gym": [
        ("Transformation", "reel", "90 din mein kitna farq aaya, khud dekho"),
        ("Workout tip", "reel", "Ghar par 10 minute, bina equipment"),
        ("Member proof", "reel", "Member khud bol raha hai, hum nahi"),
        ("Trainer intro", "photo", "Aapke coach se miliye"),
        ("Offer/trial", "carousel", "Pehla trial free, aakar dekho"),
        ("Education", "carousel", "Protein ki sahi matra kitni hai?"),
    ],
    "cafe": [
        ("Menu hero", "reel", "Humari sabse zyada order hone wali coffee"),
        ("Ambience", "photo", "Yeh corner sabka favourite kyun hai"),
        ("Customer moment", "reel", "Regular customer ki pasand"),
        ("Team intro", "photo", "Barista se miliye"),
        ("Offer", "carousel", "Weekday combo offer"),
        ("Education", "reel", "Ghar par cafe jaisi coffee kaise banayein"),
    ],
    "clinic": [
        ("Doctor intro", "photo", "Doctor sahab se miliye"),
        ("Health tip", "reel", "Roz ki 3 galtiyan jo sehat bigaadti hain"),
        ("Patient trust", "carousel", "Hum kya-kya follow karte hain, safai se ilaaj tak"),
        ("Service hero", "carousel", "Kaunsi jaanch kab karani chahiye"),
        ("Appointment", "carousel", "Appointment book karna ab aasan hai"),
        ("Myth busting", "reel", "Yeh baat sach hai ya afwah?"),
    ],
    "coaching": [
        ("Result proof", "carousel", "Is saal ke toppers, naam ke saath"),
        ("Concept tip", "reel", "2 minute mein ek mushkil concept aasan"),
        ("Student moment", "reel", "Class mein aaj kya seekha"),
        ("Teacher intro", "photo", "Aapke sir/madam se miliye"),
        ("Admissions", "carousel", "Naya batch shuru ho raha hai"),
        ("Parent trust", "carousel", "Parents ke aam sawalon ke jawab"),
    ],
    "generic": [
        ("Behind the scenes", "reel", "Parday ke peeche ka kaam dekho"),
        ("Product/service hero", "carousel", "Humari sabse strong cheez"),
        ("Customer proof", "reel", "Customer khud bol raha hai"),
        ("Team intro", "photo", "Team se miliye"),
        ("Offer/booking", "carousel", "Abhi book karne ka fayda"),
        ("Education", "carousel", "Galti jo sab karte hain, aur sahi tareeka"),
    ],
}

WEEKDAYS = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]


def build_calendar(business, city, days=30, posts_per_week=5):
    pillars = PILLARS.get(business, PILLARS["generic"])
    rows, post_no = [], 0
    for day in range(1, days + 1):
        weekday = WEEKDAYS[(day - 1) % 7]
        if weekday in ("Sun",) and posts_per_week <= 5:
            rows.append({"day": day, "weekday": weekday, "pillar": "Rest / story only",
                         "format": "story", "hook": "Poll ya question sticker lagao",
                         "caption_starter": f"{city} walon, aaj ka sawal aapke liye 👇"})
            continue
        pillar, fmt, hook = pillars[post_no % len(pillars)]
        post_no += 1
        rows.append({
            "day": day, "weekday": weekday, "pillar": pillar, "format": fmt,
            "hook": hook,
            "caption_starter": f"{hook} — {city} mein humse miliye, DM karein 'START'.",
        })
    return rows


def to_markdown(rows, business, city):
    out = [f"# 30-day Instagram calendar — {business} ({city})", "",
           "| Day | Weekday | Pillar | Format | Hook (first 2 seconds) | Caption starter |",
           "|---|---|---|---|---|---|"]
    for r in rows:
        out.append(f"| {r['day']} | {r['weekday']} | {r['pillar']} | {r['format']} "
                   f"| {r['hook']} | {r['caption_starter']} |")
    return "\n".join(out) + "\n"


def to_csv(rows):
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=list(rows[0].keys()))
    w.writeheader(); w.writerows(rows)
    return buf.getvalue()


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--business", default="generic",
                   choices=sorted(PILLARS), help="business type")
    p.add_argument("--city", default="Rajkot")
    p.add_argument("--days", type=int, default=30)
    p.add_argument("--format", choices=["md", "csv", "json"], default="md")
    args = p.parse_args(argv)
    rows = build_calendar(args.business, args.city, args.days)
    print({"md": lambda: to_markdown(rows, args.business, args.city),
           "csv": lambda: to_csv(rows),
           "json": lambda: json.dumps(rows, ensure_ascii=False, indent=2)}[args.format]())
    return 0


if __name__ == "__main__":
    sys.exit(main())
