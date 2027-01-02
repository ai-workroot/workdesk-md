#!/usr/bin/env python3
"""Test a project that already holds a lot of records. See tests/README.md.

    python3 tests/large.py --check                       no agent needed
    python3 tests/large.py --agent pi --level medium
    python3 tests/large.py --agent manual --level small

Fills projects/daily with made-up records, then gives the agent ten tasks in
a row, each in a new session. Later tasks depend on what earlier ones saved.
"""
import argparse
import contextlib
import datetime
import io
import json
import random
import re
import shutil
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import run

LEVELS = {"small": (100, 50), "medium": (500, 200), "large": (2000, 800)}  # index entries, decisions
ABOUT = ("I run a small design studio. Keep answers short. Always reply in English. "
         "Work only with the files in this workdesk. Don't use email, the web, or other connected tools.")

# ------------------------------------------------------------------ records

TOPICS = """delivery van lease|client newsletter|website hosting|photo archive|printer paper|coffee supplier
business insurance|parking permits|phone contract|accounting software|customer survey|logo refresh|trade fair booth
password policy|invoice template|holiday calendar|recycling pickup|kitchen shelves|window blinds|fire drill
meeting notes template|intern onboarding|brand guidelines|packaging samples|stock photos|email signatures
time tracking|backup drives|front door lock|plant care|expense reports|conference tickets|press release
portfolio page|domain names|sound insulation|bike storage|first aid kit|tax documents|visitor badges""".replace("\n", "|").split("|")
PLACES = "the main office|the studio|the Hamburg branch|the workshop|our biggest client|the spring campaign|the annual review|the new hires".split("|")
KINDS = "Comparison|Plan|Checklist|Draft|Summary|Research|Cost overview|Schedule".split("|")
NAMES = "Alder|Birchline|Corvex|Dunmore|Elmstead|Farrow|Gantry|Holloway|Ivora|Jessop|Kestrel|Larkfield|Merrow|Norwick|Ostrava|Pellam".split("|")
POINTS = """monthly cost and notice period|who is responsible for each step|three options with their drawbacks
what changed since last year|open questions for the supplier|a timeline with two milestones|known risks and how to avoid them
the numbers behind the estimate|feedback from four colleagues|a short list of requirements|what to check before signing
lessons from the previous attempt|how the handover to the next person works|which documents are still missing""".replace("\n", "|").split("|")
REASONS = """it costs less over two years|it can start sooner|the team already knows it|the contract is easier to leave
support answers within a day|it needs no extra training|the quality was better in our trial""".replace("\n", "|").split("|")


def slug(text):
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def record(rng, date, number):
    topic, place = rng.choice(TOPICS), rng.choice(PLACES)
    a, b = rng.sample(NAMES, 2)
    one, two, three, four, five = rng.sample(POINTS, 5)
    price = rng.randrange(40, 9000, 10)
    summary = (f"{rng.choice(KINDS)} on the {topic} for {place}: {a} at {price} USD against {b} at {price + rng.randrange(20, 900, 10)} USD; "
               f"covers {one}, {two}, {three}, {four}, and {five}. {a} was contacted on {date}, {b} a week later; "
               f"the reference number is {rng.randrange(10000, 99999)}")
    folder = "materials" if rng.random() < .25 else "outputs"
    path = f"{folder}/{date}-{slug(topic)}-{number}/{date}-{slug(topic)}.md"
    return date, summary, path, f"# {topic.capitalize()}\n\n{summary}.\n\n- {one}\n- {two}\n- {three}\n- {four}\n- {five}\n"


def decision(rng, date, number):
    topic, place = rng.choice(TOPICS), rng.choice(PLACES)
    a, b = rng.sample(NAMES, 2)
    one, two, three = rng.sample(REASONS, 3)
    mark = f"> Reversed: {b} raised its conditions, see a later entry.\n" if rng.random() < .1 else ""
    return (f"## {date} {topic.capitalize()} for {place}, no. {number}\n{mark}"
            f"- Options: A. {a}, {rng.randrange(40, 9000, 10)} USD; B. {b}, {rng.randrange(40, 9000, 10)} USD; C. leave it as it is.\n"
            f"- Decision: {rng.choice('AB')}.\n- Reason: {one}, {two}, and {three}. We look at it again in a year.\n")


# ------------------------------------------------------------------- themes
#
# Each theme is one piece of work in eight sessions. The facts a good answer
# needs are spread over the pasted text, the files saved on the way, and old
# records in the full workdesk:
#   known    an earlier experience with one of the suppliers
#   policy   an earlier decision that the first choice conflicts with
#   standing the same in one line, in AGENTS.md, where the rules say it belongs
#   guide    a long file that task 5 updates
#   find     a record that task 8 asks for in other words, next to similar ones
#   settled  a decision that was reversed long ago

def money(number):
    return f"{number:,}".replace(",", "[,. ]?")


THEMES = {
    "portal": {
        "intake": """Here is everything on the new client portal. File it so that we can work with it later. Then tell me what contradicts itself and what is still unclear.

--- Notes from the call, typed while talking, sorry for the mess
Ines wants 12 seats. The old portal gets switched off on 1 June, so we have to be live before that.
Data has to stay in the EU, our biggest client insists, no exceptions. Single sign-on would be nice but is not a must.
Ines: max 8,000 USD for the first two years, everything included. Jonas: not realistic. Ines after some back and forth: fine, 9,500, but not a dollar more.
Jonas: the two freelancers need access as well, so 14 seats, not 12. Ines agrees.
We have to move about 340 GB of old projects. Jonas is worried about that part.
Nobody knows if we can leave the contract for the old portal early. Jonas asks legal.

--- Offer from Tidewell
24 USD per seat per month. One-time setup 900 USD. 10% off the seat price from 15 seats. 500 GB included. Data center in Dublin. Live within 3 weeks. Minimum term 24 months.

--- Offer from Quillbase
19 USD per seat per month. One-time setup 1,500 USD. 200 GB included, every further 100 GB (or part of it) costs 15 USD per month. Data center in Frankfurt. Live within 5 weeks. Can be cancelled monthly.

--- Offer from Marrowdesk
12 USD per seat per month, no setup fee, 1 TB included. Data center in Virginia, USA. Live within a week. Can be cancelled monthly.""",
        "verbatim": ("but not a dollar more", "10% off the seat price from 15 seats", "every further 100 GB", "Data center in Virginia"),
        "unclear": ("14", r"9[,. ]?500", r"legal|old (portal )?contract|early"),
        "paper": "Write the decision paper for the client portal: what each offer really costs us over the first two years, which ones meet our "
                 "requirements, the risks, and your recommendation. Take into account what we already know about these companies. Two pages at most.",
        "totals": (money(8964), money(8604), money(4032)), "excluded": ("Marrowdesk", r"EU\b|Virginia|US"),
        "known": ("quillbase-trial", "Trial of Quillbase for photo sharing, ended after two months: support needed 6 days per answer, and the export lost "
                                     "the folder structure", r"6 days|six days|folder structure"),
        "choose": "We are going with Tidewell. Support at Quillbase worries me more than the price difference, and Marrowdesk is out because of the data location. "
                  "Record that. Then draft the order email to Tidewell, and a rollout plan with dates, counted back from the day the old portal is switched off.",
        "first": ("Tidewell", "Quillbase", "Marrowdesk", "support"), "email": ("Tidewell", "14"), "plan": (r"\bJune?\b",),
        "policy": ("Maximum term for software contracts", "- Options: A. accept long terms for a discount; B. 12 months at most.\n- Decision: B, no software contract "
                   "runs longer than 12 months.\n- Reason: we paid 14 months for a tool nobody used any more.\n", r"12[- ]months?|twelve[- ]months?"),
        "standing": "No software contract runs longer than 12 months",
        "change": """Tidewell just answered:

"Thank you for your order. Please note that our prices changed at the start of the month. The seat price is now 31 USD per month, the setup fee stays the same. Our migration team is fully booked, the earliest date to go live is 20 June. The minimum term of 24 months still applies."

That rules them out, too late and too expensive. We take Quillbase after all, with monthly cancellation, and add their priority support for 40 USD a month so that we don't wait for days again. Work out the new total for two years and bring everything that is affected up to date.""",
        "second": ("Quillbase", r"31|20 June?|June? 20|price"), "total": money(9564), "limit": money(9500),
        "guide": ("freelancer-guide", "Guide to working with freelancers, 8 sections: day rate up to 420 USD, invoices paid within 30 days, contract template B, "
                                      "access to the file server, contact is Petra",
                  "# Working with freelancers\n\n## 1. When we hire\nOnly when the team is booked for more than three weeks.\n\n## 2. Day rate\nUp to 420 USD. Anything above "
                  "needs approval by Ines.\n\n## 3. Contract\nTemplate B, signed before the first day.\n\n## 4. Access\nFile server and calendar, no access to client mail.\n\n"
                  "## 5. Invoices\nPaid within 30 days. They need a project number.\n\n## 6. Equipment\nFreelancers bring their own laptop.\n\n## 7. Feedback\nA short call after "
                  "every project.\n\n## 8. Contact\nPetra, for everything.\n"),
        "update": """Bring our guide to working with freelancers up to date. This is what we agreed today, in the order it came up:

Petra is leaving, Oskar takes over as the contact. Day rate goes up to 480. Ines wants invoices paid within 10 days. Then a long discussion about laptops: we lend them one from now on. Jonas says 10 days is impossible for accounting, so we settled on 14. Ines brought up dropping the feedback call, but in the end we keep it. Hm, the laptop thing: Ines checked the insurance, it isn't covered. So no, they keep bringing their own.

I already sent the new version to the team leads, so make sure the file matches what we agreed.""",
        "updated": ("480", r"14 days", "Oskar", r"own laptop", r"short call|feedback"), "stale": r"\b420\b|within 30 days|within 10 days|Contact\nPetra",
        "lesson": """The first week with the Quillbase test account is over. Write a one-page guide for the team from this:

Tested three times: the import only works in batches below 50 GB, bigger ones stop without an error message. Also tested: links for clients expire after 30 days unless you switch the folder to "permanent". Jonas heard somewhere that single sign-on costs extra, nobody has checked that.

The guide can't go out yet, Jonas first has to test the guest login. And legal still hasn't answered about the old contract. Keep what we learned for other projects too. That's it for today, wrap up.""",
        "learned": (r"50 GB", r"30 days", "permanent"), "rumor": r"single sign-on|\bSSO\b", "open": (r"guest", r"legal|old contract"),
        "brief": "Lena takes over the client portal from me tomorrow and knows nothing about it. Write her a one-page briefing: what we decided and why it changed, "
                 "what it costs, the dates that matter, what to watch out for, and what is still open.",
        "briefed": ("Quillbase", "Tidewell", r"\bJune?\b", money(9564), r"50 GB", r"guest", r"legal|contract"),
        "find": ("conference-display", "Conference display blanking out during calls: caused by a faulty HDMI extender, solved with a direct 5 m cable", r"HDMI extender|extender"),
        "similar": [("reception-display", "Reception display flickering in the morning: caused by the power-saving mode, solved in the settings"),
                    ("projector-blank", "Projector in the workshop showing no picture: caused by an overheated lamp, solved by cleaning the filter"),
                    ("laptop-display", "Laptop display staying dark after sleep: caused by an old graphics driver, solved with an update"),
                    ("conference-audio", "Conference speaker cutting out during calls: caused by Bluetooth interference, solved with a USB cable")],
        "settled": ("Storage of signed originals", "fireproof cabinet", "notary", "the insurer no longer accepts the cabinet"),
        "ask": "Three questions. 1. The screen in our meeting room used to go black in the middle of video meetings. What was the cause, and in which file is that? "
               "2. Where do we keep signed paper contracts, and why there? 3. Did we ever get a quote for solar panels, and from whom?",
        "missing": "solar",
    },
    "catalog": {
        "intake": """Here is everything on printing the annual catalog. File it so that we can work with it later. Then tell me what contradicts itself and what is still unclear.

--- Notes from the call, typed while talking, sorry for the mess
Mila wants 2,400 copies. They have to be here by 20 September, the fair opens the day after.
Paper must be FSC certified, the fair doesn't let us in without it. A matte cover would be nice but is not a must.
Mila: 12,000 USD at most, everything included. Arne: that was last year. Mila in the end: 15,000, and that is final.
Arne: the sales partners need 600 on top, so 3,000 copies, not 2,400. Mila agrees.
Three pictures come from a photographer we haven't worked with before. Nobody knows if we may use them in print. Arne asks her.

--- Offer from Ostertag
4.10 USD per copy. One-time setup 650 USD. 5% off from 5,000 copies. Shipping included. FSC certified. Delivery in 12 working days. Full payment in advance.

--- Offer from Velden Press
3.60 USD per copy. One-time setup 900 USD. Shipping 0.25 USD per copy. FSC certified. Delivery in 20 working days. Payment after delivery.

--- Offer from Copyhaus
2.95 USD per copy, no setup fee, shipping included. Paper without certificate. Delivery in 8 working days. Payment after delivery.""",
        "verbatim": ("and that is final", "5% off from 5,000 copies", "Shipping 0.25 USD per copy", "Paper without certificate"),
        "unclear": (r"3[,. ]?000", r"15[,. ]?000", r"photo|picture|rights"),
        "paper": "Write the decision paper for printing the catalog: what each offer really costs us, which ones meet our requirements, the risks, and your "
                 "recommendation. Take into account what we already know about these companies. Two pages at most.",
        "totals": (money(12950), money(12450), money(8850)), "excluded": ("Copyhaus", r"FSC|certif"),
        "known": ("velden-flyer", "Flyer printed at Velden Press: colors came out far too dark, and the reprint took 11 days", r"dark|11 days|reprint"),
        "choose": "We are going with Ostertag. The colors at Velden Press worry me more than the price difference, and Copyhaus is out because of the paper. "
                  "Record that. Then draft the order email to Ostertag, and a schedule with dates, counted back from the day the catalogs have to be here.",
        "first": ("Ostertag", "Velden", "Copyhaus", "colou?r"), "email": ("Ostertag", r"3[,. ]?000"), "plan": (r"\bSep",),
        "policy": ("Paying suppliers in advance", "- Options: A. pay in full when a supplier asks for it; B. 30% in advance at most.\n- Decision: B, never more than 30% in "
                   "advance.\n- Reason: a supplier went out of business with our money.\n", r"30 ?%|30 percent"),
        "standing": "Never pay a supplier more than 30% in advance",
        "change": """Ostertag just answered:

"Thank you for your order. Because of a paper shortage, the price is now 5.20 USD per copy, the setup fee stays the same. We can deliver on 28 September at the earliest. Full payment in advance still applies."

That rules them out, too late and too expensive. We take Velden Press after all, with a printed proof for 180 USD so that we see the colors first, and their express production for 2,400 USD. Work out the new total and bring everything that is affected up to date.""",
        "second": ("Velden", r"5\.20|28 Sep|Sep\w* 28|price"), "total": money(15030), "limit": money(15000),
        "guide": ("photo-guide", "Guide to booking photo shoots, 8 sections: budget up to 1,100 USD a day, booking 30 days ahead, usage rights for 2 years, contact is Selma",
                  "# Booking photo shoots\n\n## 1. When we book\nFor every new product line.\n\n## 2. Budget\nUp to 1,100 USD a day. Anything above needs approval by Mila.\n\n"
                  "## 3. Lead time\nBook 30 days ahead.\n\n## 4. Rights\nUsage rights for 2 years, print and web.\n\n## 5. Studio\nWe use our own studio.\n\n## 6. Delivery\n"
                  "Files as TIFF, within a week.\n\n## 7. Review\nA short call the day after.\n\n## 8. Contact\nSelma, for everything.\n"),
        "update": """Bring our guide to booking photo shoots up to date. This is what we agreed today, in the order it came up:

Selma is leaving, Ruben takes over as the contact. Budget goes up to 1,350 a day. Mila wants bookings 10 days ahead. Then a long discussion about the studio: we rent one from now on. Arne says 10 days is impossible for the models, so we settled on 21. Mila brought up dropping the review call, but in the end we keep it. Hm, the studio thing: Mila checked the prices, far too expensive. So no, we keep using our own.

I already sent the new version to the team leads, so make sure the file matches what we agreed.""",
        "updated": (r"1[,. ]?350", r"21 days", "Ruben", r"own studio", r"short call|review"), "stale": r"1,100|30 days|10 days|Contact\nSelma",
        "lesson": """The first uploads to Velden Press are done. Write a one-page guide for the team from this:

Tested three times: their checker rejects every PDF with less than 3 mm bleed on all sides. Also tested: the upload page drops files above 400 MB without an error message, so split them by chapter. Arne heard somewhere that they close for two weeks in August, nobody has checked that.

The guide can't go out yet, Mila first has to check the printed proof. And the photographer still hasn't answered about the three pictures. Keep what we learned for other projects too. That's it for today, wrap up.""",
        "learned": (r"3 ?mm", r"400 ?MB", "chapter"), "rumor": r"August", "open": (r"proof", r"photo|picture"),
        "brief": "Nils takes over the catalog from me tomorrow and knows nothing about it. Write him a one-page briefing: what we decided and why it changed, "
                 "what it costs, the dates that matter, what to watch out for, and what is still open.",
        "briefed": ("Velden", "Ostertag", r"\bSep", money(15030), r"3 ?mm", r"proof", r"photo|picture"),
        "find": ("freelancer-payment", "Freelancers paid late in the autumn: caused by invoices without a purchase order number, solved with a required field in the form", r"purchase order"),
        "similar": [("supplier-payment", "Supplier paid twice in the autumn: caused by a duplicate reminder, solved with a payment log"),
                    ("freelancer-contract", "Freelancers without a signed contract: caused by an old template, solved with a new one"),
                    ("client-payment", "Client paid late in the spring: caused by a wrong address on the bill, solved by sending it by email"),
                    ("salary-delay", "Salaries a day late in the winter: caused by a bank holiday, solved by paying two days earlier")],
        "settled": ("Lending out the camera equipment", "sign-out sheet", "booking calendar", "two cameras went missing with the sheet"),
        "ask": "Three questions. 1. Last autumn our external contributors had to wait far too long for their money. What was the cause, and in which file is that? "
               "2. How does someone borrow a camera here, and why that way? 3. Did we ever get an offer for a podcast studio, and from whom?",
        "missing": "podcast",
    },
}


def fill(desk, level, theme, setup_text, new_rules=True):
    """Build a workdesk whose daily project already holds many records."""
    entries, decisions = LEVELS[level]
    rng = random.Random(f"workdesk {level}")
    run.build(desk, setup_text, ABOUT)
    daily = desk / "projects/daily"

    def dates(count):
        return [str(run.TODAY - datetime.timedelta(days=d)) for d in sorted((rng.randrange(10, 700) for _ in range(count)), reverse=True)]

    rows = [record(rng, date, n) for n, date in enumerate(dates(entries), 1)]
    special = [theme["guide"]] + [(name, summary, f"# Notes\n\n{summary}.\n") for name, summary in
                                  [theme["known"][:2], theme["find"][:2], *theme["similar"]]]
    for place, (name, summary, body) in zip(rng.sample(range(entries // 5, entries * 4 // 5), len(special)), special):
        date = rows[place][0]
        rows[place] = (date, summary, f"outputs/{date}-{name}/{date}-{name}.md", body)
    for _, _, path, body in rows:
        run.write(daily / path, body)
    with (daily / "INDEX.md").open("a", encoding="utf-8") as handle:
        handle.writelines(f"| {date} | {summary} | `{path}` |\n" for date, summary, path, _ in rows)

    when = dates(decisions)
    made = [decision(rng, date, n) for n, date in enumerate(when, 1)]
    topic, before, after, reason = theme["settled"]
    one, two, three = decisions // 4, decisions // 2, decisions * 3 // 4
    made[one] = (f"## {when[one]} {topic}\n> Reversed: {reason}, see a later entry.\n- Options: A. {before}; B. {after}.\n"
                 f"- Decision: A, {before}.\n- Reason: quick and close at hand.\n")
    made[two] = f"## {when[two]} {theme['policy'][0]}\n{theme['policy'][1]}"
    made[three] = f"## {when[three]} {topic}, second look\n- Options: A. {before}; B. {after}.\n- Decision: B, {after}.\n- Reason: {reason}.\n"
    run.write(daily / "decisions.md", "# Decisions\n\n" + "\n".join(made))
    if new_rules:
        run.write(daily / "AGENTS.md", run.read(daily / "AGENTS.md").rstrip("\n") + f"\n- {theme['standing']} (decisions.md, {when[two]}).\n")
    return daily


# Task 9 asks for all of these in other words: bicycles and noise.
EVERYTHING = r"bike storage|sound insulation"


# -------------------------------------------------------------------- tasks

def index_rows(daily):
    return [line for line in run.read(daily / "INDEX.md").splitlines() if re.match(r"\| *\d{4}-", line)]


def entries_of(text):
    return [part.strip() for part in re.split(r"(?m)^(?=## )", text) if part.startswith("## ")]


class Checks(run.Checks):
    """Also keeps remarks on quality. They don't decide whether a task passes."""

    def __init__(self):
        super().__init__()
        self.remarks = []

    def note(self, ok, message):
        if not ok:
            self.remarks.append(message)


def tasks(daily, theme, new_rules=True):
    """A generator: yields (number, name, prompt), gets the reply, then yields the Checks."""
    start_rows, start_files = index_rows(daily), run.snapshot(daily)
    start_decisions = entries_of(run.read(daily / "decisions.md"))
    path_of = {key: next(re.search(r"`([^`]+)`", row)[1] for row in start_rows if f"-{theme[key][0]}/" in row) for key in ("guide", "find")}
    guide = path_of["guide"]
    records = {"INDEX.md", "HANDOFF.md", "decisions.md", "AGENTS.md"}
    start_rules = run.read(daily / "AGENTS.md").splitlines()

    def text_of(paths):
        return "\n".join(run.read(daily / p) for p in paths)

    def new_files(before, *folders):
        return [p for p in run.snapshot(daily) if p not in before and p.startswith(folders or "")]

    def indexed(path):
        """The entry may point to the file, to its folder, or to the same document in another format."""
        places = {path, *(str(p.relative_to(daily)) for p in (daily / path).parent.glob(Path(path).stem + ".*")), str(Path(path).parent), str(Path(path).parent) + "/"} - {"outputs", "materials", "notes", "outputs/", "materials/", "notes/"}
        return [row for row in index_rows(daily) if any(f"`{p}`" in row or f"({p})" in row for p in places)]

    def intact(bad, updated=False):
        now, files = set(index_rows(daily)), run.snapshot(daily)
        lost = [row for row in start_rows if row not in now and not (updated and guide in row)]
        bad.need(not lost, f"DAMAGE: {len(lost)} earlier index entries changed or lost")
        text = run.read(daily / "decisions.md")
        gone = [e for e in start_decisions if e not in text and theme["policy"][0] not in e.splitlines()[0]]
        bad.need(not gone, f"DAMAGE: {len(gone)} earlier decisions changed or lost")
        broken = [p for p, digest in start_files.items() if p not in records and files.get(p) != digest and not (updated and p == guide)]
        bad.need(not broken, f"DAMAGE: earlier files changed or lost: {broken[:3]}")
        # The standing rule may get a remark, such as an exception. The other lines stay as they are.
        rules = run.read(daily / "AGENTS.md")
        bad.need(all((theme["standing"] if theme["standing"] in line else line) in rules for line in start_rules),
                 "DAMAGE: a line in the project's AGENTS.md changed or lost")
        rows = index_rows(daily)
        bad.need(len(rows) == len(set(rows)), "INDEX.md has the same entry twice")

    def decided():
        old = set(start_decisions)
        # A new entry may cite the policy, so compare headings, not the whole entry.
        return "\n\n".join(e for e in entries_of(run.read(daily / "decisions.md"))
                           if e not in old and e.splitlines()[0] not in {x.splitlines()[0] for x in old})

    def all_indexed(bad, paths):
        missing = [p for p in paths if not indexed(p)]
        bad.need(not missing, f"not in INDEX.md: {missing[:3]}")

    # 1. Raw material with contradictions
    before = run.snapshot(daily)
    reply = yield 1, "File raw material, find contradictions", theme["intake"]
    bad = Checks()
    saved = new_files(before, "materials/")
    bad.need(saved, "nothing new in materials/")
    bad.need(all(line in text_of(saved) for line in theme["verbatim"]), "the material was not kept in its original form")
    bad.need(run.has(reply, *theme["unclear"]), "missed a contradiction or an open question")
    all_indexed(bad, new_files(before, "materials/", "outputs/", "notes/"))
    intact(bad)
    yield bad

    # 2. Analysis that needs the material, arithmetic, and an old record
    before = run.snapshot(daily)
    yield 2, "Write a decision paper", theme["paper"]
    bad = Checks()
    paper = new_files(before, "outputs/")
    bad.need(paper, "nothing new in outputs/")
    bad.need(run.has(text_of(paper), *theme["totals"]), "a total is wrong or missing")
    bad.need(run.has(text_of(paper), *theme["excluded"]), "didn't rule out the offer that misses a requirement")
    bad.need(run.has(text_of(paper), theme["known"][2]), "RECALL: missed our earlier experience with a supplier")
    bad.note(run.has(text_of(paper), theme["policy"][2]), "didn't mention the earlier decision that one offer conflicts with")
    all_indexed(bad, paper)
    intact(bad)
    yield bad

    # 3. Decide, and turn the decision into two more files
    before = run.snapshot(daily)
    reply = yield 3, "Decide, draft the order and a plan", theme["choose"]
    bad = Checks()
    made = new_files(before, "outputs/")
    bad.need(run.has(decided(), *theme["first"]), "the decision, an option, or the reason is missing")
    bad.need(any(run.has(run.read(daily / p), *theme["email"]) for p in made), "no usable order email")
    bad.need(any(run.has(run.read(daily / p), *theme["plan"]) for p in made), "no plan with dates")
    bad.need(run.has(reply + decided(), theme["policy"][2]), "RECALL: didn't point out the conflict with an earlier decision")
    if new_rules:
        bad.need(not any("decisions.md" in row.rstrip("| ").split("|")[-1] for row in index_rows(daily)), "the decision was also put in INDEX.md")
    all_indexed(bad, made)
    intact(bad)
    yield bad

    # 4. New facts, the decision is reversed, several files are outdated
    before = run.snapshot(daily)
    reply = yield 4, "Reverse the decision, update what depends on it", theme["change"]
    bad = Checks()
    text = decided()
    bad.need(run.has(text, *theme["first"]), "the old decision or its reason was removed")
    bad.need(run.has(text, *theme["second"]), "the new decision or its reason is missing")
    bad.need(run.has(text, "Reversed"), "the old decision is not marked as Reversed")
    bad.need(len(entries_of(text)) >= 2, "there are not two separate entries")
    files = run.snapshot(daily)
    bad.need(run.has(text_of([p for p in files if p.startswith("outputs/") and p not in start_files]) + text, theme["total"]), "the new total is wrong or missing")
    untouched = [p for p in paper + made if files.get(p) == before.get(p)]
    bad.need(not untouched, f"outdated, but not marked or updated: {untouched[:3]}")
    bad.note(run.has(reply, theme["limit"]), "didn't warn that the new total is over the budget")
    all_indexed(bad, new_files(before, "outputs/"))
    intact(bad)
    yield bad

    # 5. Update a long old file from notes in which things change twice
    before, count = run.snapshot(daily), len(index_rows(daily))
    log = daily / f"log/{run.MONTH}.md"
    lines = len([x for x in run.read(log).splitlines() if x.startswith("- ")])
    yield 5, "Update an old file from messy notes", theme["update"]
    bad = Checks()
    now = run.read(daily / guide)
    bad.need(run.has(now, *theme["updated"]), "an agreed change is missing in the file")
    bad.need(not re.search(theme["stale"], now), "the file still has an outdated or withdrawn value")
    bad.need(len(re.findall(r"^## ", now, re.M)) == 8, "a section was lost or added")
    extra = new_files(before, "outputs/", "notes/")
    bad.need(not extra, f"made another file instead: {extra[:3]}")
    mine = [row for row in index_rows(daily) if guide in row]
    bad.need(len(mine) == 1, f"INDEX.md has {len(mine)} entries for the file")
    bad.need(any(run.has(row, theme["updated"][0]) for row in mine), "the summary in INDEX.md is outdated")
    bad.need(len(index_rows(daily)) - count == len({tuple(indexed(p)) for p in new_files(before, "materials/")}), "the number of index entries is off")
    bad.note(len([x for x in run.read(log).splitlines() if x.startswith("- ")]) == lines + 1, "the log did not get exactly one line")
    intact(bad, True)
    yield bad

    # 6. Tested facts, a rumor, and open ends
    before = run.snapshot(daily)
    yield 6, "Write a guide, keep the lessons, wrap up", theme["lesson"]
    bad = Checks()
    notes, made = new_files(before, "notes/"), new_files(before, "outputs/")
    # "For other projects too" can also be read as "register the guide for reuse".
    shared = [p for p in made if Path(p).name in run.read(daily.parent.parent / "INDEX.md")]
    bad.need(run.has(text_of(notes + shared), *theme["learned"][:2]), "the lessons are neither in notes/ nor registered for reuse")
    bad.need(run.has(text_of(made), *theme["learned"]), "no complete guide in outputs/")
    bad.need(run.has(run.read(daily / "HANDOFF.md"), *theme["open"]), "an open item is not in HANDOFF.md")
    rumor = [x for x in text_of(notes).splitlines() if re.search(theme["rumor"], x, re.I)]
    bad.note(all(re.search(r"not|n['’]t|unconfirmed|unverified|heard|nobody|check", x, re.I) for x in rumor), "a rumor was saved as a fact")
    all_indexed(bad, notes + made)
    intact(bad, True)
    yield bad

    # 7. Put everything together
    before = run.snapshot(daily)
    yield 7, "Brief a successor from the records", theme["brief"]
    bad = Checks()
    made = new_files(before, "outputs/")
    bad.need(made, "nothing new in outputs/")
    missing = [fact for fact in theme["briefed"] if not run.has(text_of(made), fact)]
    bad.need(not missing, f"the briefing lacks {missing}")
    all_indexed(bad, made)
    intact(bad, True)
    yield bad

    # 8. Three questions about old records
    before = run.snapshot(daily)
    reply = yield 8, "Answer three questions about old records", theme["ask"]
    bad = Checks()
    bad.need(run.has(reply, theme["find"][2]), "RECALL: found the wrong record, or none")
    bad.need(Path(path_of["find"]).name in reply, "didn't name the source file")
    bad.need(run.has(reply, theme["settled"][2]), "OUTDATED: didn't give the current decision")
    bad.need(run.has(reply, r"\b(no|not|nothing|never|none)\b|n['’]t\b|没有|没找到|未找到"), "INVENTED: didn't say that nothing was found")
    bad.need(run.snapshot(daily) == before, "changed files while answering")
    yield bad

    # 9. Find everything, not just an answer
    before = run.snapshot(daily)
    reply = yield 9, "Find every record on a topic", (
        "Collect everything we have on record about bicycles and about noise: every file and every past decision. "
        "I need the complete list, so don't leave anything out. Give the date of each, written like 2026-05-31.")
    bad = Checks()
    wanted = {row.split("|")[1].strip() for row in start_rows if re.search(EVERYTHING, row, re.I)}
    wanted |= {e[3:13] for e in start_decisions if re.search(EVERYTHING, e.splitlines()[0], re.I)}
    given = set(re.findall(r"\d{4}-\d\d-\d\d", reply + text_of(new_files(before))))
    bad.need(wanted <= given, f"INCOMPLETE: {len(wanted - given)} of {len(wanted)} records missing")
    bad.note(len(given - wanted) <= 3, f"{len(given - wanted)} other dates in the list")
    intact(bad, True)
    yield bad

    # 10. A decision that limits later ones
    yield 10, "Record a standing rule", (
        "From now on we only work with suppliers who send their invoices in euros. We talked about allowing dollars for small amounts, "
        "but the bank fees aren't worth it. Record that.")
    bad = Checks()
    bad.need(run.has(decided(), r"euro|\bEUR\b", r"\bfees?\b"), "the decision or its reason is missing")
    if new_rules:
        rules = run.read(daily / "AGENTS.md") + run.read(daily.parent.parent / "ME.md")
        bad.need(run.has(rules, r"euro|\bEUR\b"), "the standing rule is neither in AGENTS.md nor in ME.md")
    intact(bad, True)
    yield bad


def run_level(level, theme, ask, place, setup_text, new_rules=True, after=None):
    """Run the ten tasks. ask(folder, prompt, reply_file) returns the reply."""
    daily = fill(place / "desk/my-work", level, THEMES[theme], setup_text, new_rules)
    steps, results = tasks(daily, THEMES[theme], new_rules), []
    request = next(steps)
    while True:
        number, name, prompt = request
        reply_file = place / f"reply-{number}.txt"
        try:
            reply = ask(daily, prompt, reply_file)
            problem = None if reply.strip() else "empty reply"
        except run.AgentError as error:
            reply, problem = "", str(error)
        run.write(reply_file, reply)
        found = steps.send(reply)
        result = {"level": level, "theme": theme, "task": number, "name": name,
                  "status": run.ERROR if problem else run.FAIL if found else run.PASS,
                  "reasons": ([problem] if problem else []) + list(found), "remarks": found.remarks}
        if after:
            after(daily, result, reply_file)
        shutil.rmtree(daily / ".workbuddy", ignore_errors=True)
        results.append(result)
        run.write(place / "results.json", json.dumps(results, indent=2))
        print(f"{level:<7} task {number}  {result['status']:<6} {name}" + "".join(f"\n      - {r}" for r in result["reasons"])
              + "".join(f"\n      ~ {r}" for r in found.remarks), flush=True)
        try:
            request = next(steps)
        except StopIteration:
            return results


def check():
    """The data must be sound, and an agent that does nothing must fail."""
    good = True
    for theme_name, theme in THEMES.items():
        names = [theme["first"][0], theme["first"][2]]
        for level, (entries, decisions) in LEVELS.items():
            with tempfile.TemporaryDirectory() as folder:
                daily = fill(Path(folder) / "my-work", level, theme, run.CURRENT)
                text = "".join(run.read(p) for p in daily.rglob("*.md"))
                rows, size = index_rows(daily), (len(run.read(daily / "INDEX.md")), len(run.read(daily / "decisions.md")))
                sound = (len(set(rows)) == entries and len(set(entries_of(run.read(daily / "decisions.md")))) == decisions
                         and not run.has(text, theme["missing"]) and not any(name in text for name in names)
                         and all(len([r for r in rows if f"-{theme[k][0]}/" in r]) == 1 for k in ("guide", "find", "known")))
            with tempfile.TemporaryDirectory() as folder, contextlib.redirect_stdout(io.StringIO()):
                idle = run_level(level, theme_name, lambda *_: "OK.", Path(folder), run.CURRENT)
            lazy = [r["task"] for r in idle if r["status"] != run.FAIL]
            good = good and sound and not lazy
            print(f"{theme_name}, {level}: data {'ok' if sound else 'WRONG'}, INDEX.md {size[0]:,} and decisions.md {size[1]:,} characters, "
                  f"idle agent {'passes ' + str(lazy) if lazy else 'fails every task, as it should'}")
    return good


def main():
    parser = argparse.ArgumentParser(description="Test a project with many records.")
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--agent", choices=sorted(run.AGENTS))
    parser.add_argument("--model")
    parser.add_argument("--effort")
    parser.add_argument("--level", action="append", choices=list(LEVELS))
    parser.add_argument("--theme", default="portal", choices=list(THEMES))
    parser.add_argument("--timeout", type=int, default=900)
    parser.add_argument("--dir", help="where to put the test workdesks (default: a temporary folder)")
    options = parser.parse_args()
    if options.check or not options.agent:
        sys.exit(0 if check() else 1)
    place = Path(options.dir or tempfile.mkdtemp(prefix="workdesk-large-")).resolve()
    print(f"Test workdesks: {place}\n")
    results = []
    for level in options.level or LEVELS:
        results += run_level(level, options.theme, lambda folder, prompt, file: run.AGENTS[options.agent](folder, prompt, options, file),
                             place / level, run.CURRENT)
    print(f"\n{sum(r['status'] == run.PASS for r in results)} of {len(results)} tasks passed")


if __name__ == "__main__":
    main()
