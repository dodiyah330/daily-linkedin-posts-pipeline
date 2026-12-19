#!/usr/bin/env python3
"""
7 days x 2 carousels (3 slides) for Hitesh's personal LinkedIn feed.
US SaaS AI-automation audience. Writes HTML, PNGs, PDFs, and schedule JSON.

Analytics this batch is built from (creator analytics, 28 days ending 2026-12-12):
  1,031 impressions (+58%), 525 members reached, 30 reactions, 0 comments.
  Best post was a human story (679 impressions, 29 engagements).
  News-relay posts landed at 129 and 69 with almost no response.
  Audience is still Greater Ahmedabad / IT services / entry-level engineers,
  so every post names a US operator, a US tool, and a dollar or hour outcome.
"""
import datetime
import html
import json
import os
import subprocess

BASE = os.path.dirname(os.path.abspath(__file__))
os.chdir(BASE)

START = datetime.date(2026, 12, 12)
PORTFOLIO = "https://hitesh-dodiya.netlify.app/"
LINKEDIN = "https://www.linkedin.com/in/hiteshdodiyaa"
SITE = "hitesh-dodiya.netlify.app"

# IST clock times. LinkedIn account timezone is IST.
# Morning ~ 8:00-9:30 AM Eastern. Afternoon ~ 12:00 PM Eastern.
MORNING = {0: "6:00 PM", 1: "5:30 PM", 2: "6:00 PM", 3: "5:30 PM", 4: "6:30 PM", 5: "7:00 PM", 6: "7:00 PM"}
AFTERNOON = {0: "9:30 PM", 1: "9:30 PM", 2: "9:30 PM", 3: "9:30 PM", 4: "9:00 PM", 5: "10:00 PM", 6: "10:00 PM"}

# Each post: topic, cover, stat, story lines, ask, caption (without footer links).
POSTS = [
    {
        "topic": "Reps walking into US demos cold",
        "eyebrow": "For US sales teams",
        "headline": "Your rep opens the demo and still does not know the account.",
        "accent": "does not know",
        "stat": "15 hrs",
        "stat_label": "a week lost to tab-hopping before calls",
        "story_title": "I stopped the research scramble.",
        "lines": [
            "A 40-person US SaaS team had notes in LinkedIn, HubSpot, and the company site.",
            "Calendly booking now enriches the domain and drafts 3 talking points.",
            "The brief hits the rep's Slack 10 minutes before the call.",
        ],
        "proof": "About 12 hours back per rep each week. Demo-to-close up about 14% in 30 days.",
        "ask": "Comment AUTO and I will name 3 automations for your CRM and calendar.",
        "caption": """Your AE is still researching the account while the prospect is already on Zoom.

I built this for a US B2B SaaS team of about 40. SDRs were burning ~15 hours a week across LinkedIn, HubSpot, and the company site. Demos started cold.

Now a Calendly booking enriches the company, drafts 3 talking points, and drops a brief in Slack 10 minutes before the call.

- ~12 hours back per rep, every week
- Demo-to-close up about 14% in the first month
- The rep still edits the brief. Nothing sends itself.

Comment AUTO if you want 3 ideas for your stack.

Portfolio: https://hitesh-dodiya.netlify.app/
LinkedIn: https://www.linkedin.com/in/hiteshdodiyaa""",
    },
    {
        "topic": "Stripe failed payments nobody sees",
        "eyebrow": "For US finance ops",
        "headline": "Failed cards sit in Stripe until someone remembers to look.",
        "accent": "remembers to look",
        "stat": "Same day",
        "stat_label": "the AE hears about it, not next Monday",
        "story_title": "A failed payment should not wait for a human.",
        "lines": [
            "Stripe webhook fires the moment a renewal card fails.",
            "A short draft explains the amount, the plan, and the last successful charge.",
            "The account owner gets it in Slack before the customer churns quietly.",
        ],
        "proof": "No more Monday surprise when finance exports the failed-payment list.",
        "ask": "Comment AUTO if failed renewals still live in a Stripe tab.",
        "caption": """A failed renewal should not be a Monday spreadsheet.

On a US SaaS stack I wired Stripe to Slack. Card fails, a short note is drafted (amount, plan, last good charge), and the AE sees it the same day.

- The customer is still in the product, not already gone
- Finance stops exporting a failed-payment CSV
- A person still sends the note. The robot only writes it.

Comment AUTO and tell me if this is Stripe, a billing tool, or a spreadsheet.

Portfolio: https://hitesh-dodiya.netlify.app/
LinkedIn: https://www.linkedin.com/in/hiteshdodiyaa""",
    },
    {
        "topic": "Signed contract, manual onboarding",
        "eyebrow": "For US customer success",
        "headline": "The contract is signed. Then someone builds the account by hand.",
        "accent": "by hand",
        "stat": "45 min",
        "stat_label": "of copy-paste after every DocuSign",
        "story_title": "Handoff should take one coffee, not a meeting.",
        "lines": [
            "DocuSign fires when the US customer signs.",
            "Seats, tier, and contract value come off the PDF.",
            "Tenant, Slack channel, and a HubSpot welcome draft appear for CS to approve.",
        ],
        "proof": "That handoff dropped from 45 minutes to under 3. Zero wrong-tier setups in 8 weeks.",
        "ask": "Comment AUTO if a signed deal still starts a checklist in someone's head.",
        "caption": """The deal is won. Then CS spends 45 minutes creating the Slack channel, the tenant, and the welcome email.

I automated that handoff for a US B2B team. Signed DocuSign pulls seats and tier, provisions the account, opens #client-name, and drafts the HubSpot welcome for a human to send.

- 45 minutes down to under 3
- No wrong plan in 8 weeks after launch
- CS still approves the welcome. They just stop retyping the contract.

Comment AUTO if your new customers wait on a manual setup.

Portfolio: https://hitesh-dodiya.netlify.app/
LinkedIn: https://www.linkedin.com/in/hiteshdodiyaa""",
    },
    {
        "topic": "Support tickets waiting overnight",
        "eyebrow": "For US support leads",
        "headline": "The ticket arrived at 4 PM ET. The first reply landed the next morning.",
        "accent": "next morning",
        "stat": "11 hrs",
        "stat_label": "median first response, before the draft",
        "story_title": "People should approve answers, not hunt for them.",
        "lines": [
            "Intercom ticket comes in and gets a plain-language intent.",
            "The draft pulls the 3 Notion articles that actually match.",
            "A teammate approves it in Slack. Median reply fell to 47 minutes.",
        ],
        "proof": "About 60% of simple tickets left with one edit, not a hunt through the help center.",
        "ask": "Comment AUTO if your help center is a graveyard of good answers.",
        "caption": """US customers do not experience your 11-hour first response as "we'll get to it."

A productized SaaS I worked with had 200+ tickets a week and answers living in Notion. Incoming Intercom tickets now get a draft with the right articles. A person approves it in Slack.

- First response: 11 hours down to 47 minutes
- About 60% of simple tickets need one edit
- Nobody auto-sends to an angry customer

Comment AUTO if your team still copies from a doc.

Portfolio: https://hitesh-dodiya.netlify.app/
LinkedIn: https://www.linkedin.com/in/hiteshdodiyaa""",
    },
    {
        "topic": "9 AM ET standup with no numbers",
        "eyebrow": "For US founders",
        "headline": "Standup starts at 9 AM ET. The numbers are still in five tabs.",
        "accent": "five tabs",
        "stat": "10 hrs",
        "stat_label": "a week an engineer used to spend on the snapshot",
        "story_title": "Leadership should read the day, not assemble it.",
        "lines": [
            "Overnight job pulls MRR, churn, and the top support themes.",
            "Five bullets get written in plain English, plus one chart.",
            "It lands in Slack before the East Coast standup.",
        ],
        "proof": "The founder stopped asking engineering for a morning export.",
        "ask": "Comment AUTO if your standup opens with \"can someone pull the numbers?\"",
        "caption": """If the 9 AM ET standup starts with a scramble for MRR, the meeting is already late.

I built a nightly snapshot for a US product team: Stripe and the database in, five plain bullets and a chart out, posted to Slack before the East Coast is at their desks.

- About 10 hours a week back from manual reporting
- A spike in churn pages a person, it does not wait for Friday
- The founder reads it. Engineering stopped being the reporting team.

Comment AUTO if your morning still starts in a SQL tab.

Portfolio: https://hitesh-dodiya.netlify.app/
LinkedIn: https://www.linkedin.com/in/hiteshdodiyaa""",
    },
    {
        "topic": "Zapier breaking on a real US stack",
        "eyebrow": "For Series A ops",
        "headline": "Zapier was fine until the second webhook started failing quietly.",
        "accent": "failing quietly",
        "stat": "No log",
        "stat_label": "when a no-code zap drops a US customer's event",
        "story_title": "At some point you need a receipt, not another zap.",
        "lines": [
            "HubSpot, Stripe, and Slack do not fail in a way Zapier explains.",
            "A small Python worker retries, records the attempt, and tells you which step died.",
            "You can show an auditor what happened. A zap history is not that.",
        ],
        "proof": "This is the usual week I get hired: the zap works in the demo and fails on a real renewal.",
        "ask": "Comment AUTO if a zap is held together with a Slack reminder.",
        "caption": """Zapier is a good start. It is a bad system of record.

US Series A teams hit this when HubSpot, Stripe, and Slack all need to agree and someone has to explain a missed event. I replace that knot with a small worker that retries and writes down what it did.

- You can see which step failed
- A person gets pinged only when it actually needs them
- SOC 2 questions stop being "scroll the zap history"

Comment AUTO if no-code is quietly dropping work.

Portfolio: https://hitesh-dodiya.netlify.app/
LinkedIn: https://www.linkedin.com/in/hiteshdodiyaa""",
    },
    {
        "topic": "Calendly no-shows with no context",
        "eyebrow": "For US AEs",
        "headline": "They booked. They no-showed. You still do not know why they booked.",
        "accent": "why they booked",
        "stat": "10 min",
        "stat_label": "before the call, the brief should already exist",
        "story_title": "The no-show hurts less when the next one is prepared.",
        "lines": [
            "Every Calendly hold on a US calendar kicks off the same prep.",
            "Company site, role, and likely pain land in one Slack note.",
            "If they no-show, the note is ready for the reschedule. Nobody redoes the tabs.",
        ],
        "proof": "The prep cost stays even when the meeting does not.",
        "ask": "Comment AUTO if no-shows also waste the research.",
        "caption": """A no-show should waste the slot, not the afternoon of research before it.

For US demo calendars I attach the prep to the booking, not to the hope that someone shows up. Calendly in, a short Slack brief out. If they ghost, the reschedule still has the note.

- Research happens once
- The AE walks in knowing the company even on a reschedule
- You stop paying for the same LinkedIn tab three times

Comment AUTO if your calendar and your research do not talk.

Portfolio: https://hitesh-dodiya.netlify.app/
LinkedIn: https://www.linkedin.com/in/hiteshdodiyaa""",
    },
    {
        "topic": "HubSpot notes living in three places",
        "eyebrow": "For US revops",
        "headline": "The truth about the account is split across three tools.",
        "accent": "three tools",
        "stat": "1 note",
        "stat_label": "should be enough before a US demo",
        "story_title": "Revops should not be a human copy machine.",
        "lines": [
            "LinkedIn has the person. The site has the product. HubSpot has a stale deal.",
            "One pass writes a single note back into the CRM.",
            "The next AE does not inherit a blank record.",
        ],
        "proof": "The win is not more data. It is one place the team trusts.",
        "ask": "Comment AUTO if your CRM is the last place the truth shows up.",
        "caption": """If the real story of a US account lives in Slack and the CRM is a graveyard, your forecast is a guess.

I write one note back into HubSpot from the pages a rep already opens: who they are, what the company sells, and the likely pain. The next person does not start from zero.

- One note, not three tabs
- New AEs inherit context
- HubSpot stops being the tool you update after the call, if you remember

Comment AUTO and tell me which CRM is behind.

Portfolio: https://hitesh-dodiya.netlify.app/
LinkedIn: https://www.linkedin.com/in/hiteshdodiyaa""",
    },
    {
        "topic": "Founder still assembling the KPI note",
        "eyebrow": "For US operators",
        "headline": "You should not be the person who assembles the company update.",
        "accent": "assembles",
        "stat": "8 AM",
        "stat_label": "ET, the note is already in Slack",
        "story_title": "A company update can be boring and still be on time.",
        "lines": [
            "MRR, churn, and the support theme that actually moved.",
            "Written like a person, not a dashboard export.",
            "Posted before the founder asks for it.",
        ],
        "proof": "The standup uses the note. It does not create the note.",
        "ask": "Comment AUTO if you are still the one screenshotting Stripe.",
        "caption": """The founder should not be the reporting layer.

A US team I work with gets a plain Slack note before 8 AM Eastern: what moved in revenue, what broke in support, and whether churn needs a person today.

- No one builds the update by hand
- The language is something a non-engineer will read
- Alerts fire on a threshold, not on a feeling

Comment AUTO if the morning update is still you.

Portfolio: https://hitesh-dodiya.netlify.app/
LinkedIn: https://www.linkedin.com/in/hiteshdodiyaa""",
    },
    {
        "topic": "Wrong plan provisioned for a new logo",
        "eyebrow": "For US onboarding",
        "headline": "New logo. Wrong plan. The customer feels it on day one.",
        "accent": "day one",
        "stat": "0",
        "stat_label": "wrong-tier accounts in the 8 weeks after",
        "story_title": "The contract already knows the tier. Read it.",
        "lines": [
            "Seat count and SLA live in the signed PDF, not in someone's memory.",
            "The tenant is created from those fields, not from a Slack guess.",
            "CS reviews the welcome. They do not retype the order form.",
        ],
        "proof": "Fast onboarding that is wrong is worse than slow onboarding.",
        "ask": "Comment AUTO if a new customer has ever landed on the wrong plan.",
        "caption": """A fast onboarding that provisions the wrong tier is not fast. It is a support ticket with your logo on it.

After a US team kept mistyping seats and plan names, I pulled those fields off the signed contract and created the tenant from that. A person still checks the welcome email.

- Wrong tier: none in the next 8 weeks
- Setup time under 3 minutes
- The contract is the source, not a Slack message

Comment AUTO if day-one setup still depends on memory.

Portfolio: https://hitesh-dodiya.netlify.app/
LinkedIn: https://www.linkedin.com/in/hiteshdodiyaa""",
    },
    {
        "topic": "No audit trail when a US customer asks",
        "eyebrow": "For US ops and security",
        "headline": "A customer asks what your automation did. The answer is a shrug.",
        "accent": "a shrug",
        "stat": "1 log",
        "stat_label": "per step, so you can answer without a war room",
        "story_title": "If it touches billing or access, write it down.",
        "lines": [
            "Each step records what it received and what it changed.",
            "Retries are visible. Silent failure is not a feature.",
            "When security asks, you open a log, not a group chat.",
        ],
        "proof": "US buyers ask this earlier than founders expect. Series A is not too soon.",
        "ask": "Comment AUTO if you could not explain yesterday's automation to a customer.",
        "caption": """US buyers ask a simple question: what did your system change, and can you prove it?

Zaps do not answer that well. The workers I ship for billing, access, and CRM updates keep a line per step. If it fails, it says where. If it succeeds, you can show it.

- Useful the week a customer disputes a change
- Useful the week security reviews you
- A person is still in the loop for anything a customer will read

Comment AUTO if your automations have no paper trail.

Portfolio: https://hitesh-dodiya.netlify.app/
LinkedIn: https://www.linkedin.com/in/hiteshdodiyaa""",
    },
    {
        "topic": "Welcome email written from scratch",
        "eyebrow": "For US CS teams",
        "headline": "Every new customer gets a welcome email that someone typed from scratch.",
        "accent": "from scratch",
        "stat": "1 draft",
        "stat_label": "waiting in HubSpot, with their actual plan in it",
        "story_title": "The welcome can sound human and still be ready.",
        "lines": [
            "It uses their company name, seat count, and the tier they bought.",
            "CS edits tone. They do not hunt for the contract.",
            "The customer is not waiting on a blank Gmail draft.",
        ],
        "proof": "Personal does not have to mean retyped.",
        "ask": "Comment AUTO if your welcome email is still a copy of the last one.",
        "caption": """A welcome email that is copied from the last customer is how the wrong plan name goes out.

For a US CS team, the draft is built from the signed deal: name, seats, tier. They change a sentence if they want. They do not start from a blank page.

- The customer hears their own plan, not last quarter's
- CS spends the time on the relationship
- Nothing sends until a person says so

Comment AUTO if onboarding email is still a template you pray is right.

Portfolio: https://hitesh-dodiya.netlify.app/
LinkedIn: https://www.linkedin.com/in/hiteshdodiyaa""",
    },
    {
        "topic": "Two build slots for US teams",
        "eyebrow": "This month",
        "headline": "I take two automation builds a month. Both are for operators, not slide decks.",
        "accent": "two",
        "stat": "15 min",
        "stat_label": "to see if your stack is even a fit",
        "story_title": "What those builds usually are.",
        "lines": [
            "Demo prep: Calendly, CRM, Slack brief before the call.",
            "Money: Stripe failures and renewals that tell a person the same day.",
            "Handoff: signed contract to tenant, channel, and welcome draft.",
        ],
        "proof": "Fixed price. You know the scope before anyone writes code.",
        "ask": "Comment AUTO and I will tell you if one of the two slots fits.",
        "caption": """I keep two build slots a month for US teams who are past Zapier and not ready to hire a platform team.

Typical work: demo prep into Slack, failed payments that notify the AE, or a signed contract that sets up the account without retyping.

- Free 15-minute look at the stack first
- Fixed price once the scope is obvious
- I do not sell a platform. I wire the tools you already pay for.

Comment AUTO if you want to know whether you are one of the two.

Portfolio: https://hitesh-dodiya.netlify.app/
LinkedIn: https://www.linkedin.com/in/hiteshdodiyaa""",
    },
    {
        "topic": "Tell me your stack",
        "eyebrow": "A simple ask",
        "headline": "Send the three tools your team actually lives in.",
        "accent": "three tools",
        "stat": "3 ideas",
        "stat_label": "back, specific to that stack, not a generic audit PDF",
        "story_title": "I only need the boring list.",
        "lines": [
            "CRM. Where the deal truth is supposed to live.",
            "Chat. Where the team actually talks.",
            "The tool that starts the work: Calendly, Stripe, Intercom, or the contract.",
        ],
        "proof": "If I cannot see a real handoff in that list, I will say so.",
        "ask": "Comment AUTO plus those three names.",
        "caption": """If you run a US team, reply with three names: the CRM, the chat tool, and the thing that starts the work.

I will send back 3 automations that fit that list. Not a 20-page audit. If there is nothing worth building, I will say that too.

- HubSpot or Salesforce
- Slack or Teams
- Calendly, Stripe, Intercom, DocuSign, or whatever you actually use

Comment AUTO and the three tools.

Portfolio: https://hitesh-dodiya.netlify.app/
LinkedIn: https://www.linkedin.com/in/hiteshdodiyaa""",
    },
]


def esc(value):
    return html.escape(str(value or ""), quote=True)


def headline_html(text, accent):
    safe = esc(text)
    bit = esc(accent)
    if bit and bit in safe:
        return safe.replace(bit, f"<em>{bit}</em>", 1)
    return safe


CSS_COVER = """
@import url('https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=Outfit:wght@400;500;600;700&display=swap');
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1080px;height:1080px;overflow:hidden;background:#14161C;color:#F4F1EA;font-family:Outfit,sans-serif}
.slide{width:1080px;height:1080px;padding:72px 76px 64px;display:flex;flex-direction:column;position:relative}
.slide:before{content:"";position:absolute;width:520px;height:520px;right:-120px;top:-160px;background:radial-gradient(circle,rgba(232,146,74,.35),transparent 68%);pointer-events:none}
.top{display:flex;justify-content:space-between;align-items:center;font-size:18px;letter-spacing:.16em;text-transform:uppercase;color:#E8924A;font-weight:600}
.n{color:#A7A39A;letter-spacing:.12em}
h1{margin-top:88px;font-family:"Instrument Serif",serif;font-weight:400;font-size:78px;line-height:.98;letter-spacing:-1.5px;max-width:900px}
h1 em{font-style:italic;color:#F0B27A}
.grow{flex:1}
.stat{border-top:1px solid rgba(244,241,234,.16);padding-top:28px}
.num{font-family:"Instrument Serif",serif;font-size:92px;line-height:.85;color:#F4F1EA}
.label{margin-top:14px;max-width:760px;font-size:26px;line-height:1.3;color:#C9C3B8;font-weight:500}
"""

CSS_STORY = """
@import url('https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@1&family=Outfit:wght@400;500;600;700&display=swap');
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1080px;height:1080px;overflow:hidden;background:#F6F1E8;color:#1C1A17;font-family:Outfit,sans-serif}
.slide{width:1080px;height:1080px;padding:68px 76px 60px;display:flex;flex-direction:column}
.top{display:flex;justify-content:space-between;font-size:18px;letter-spacing:.16em;text-transform:uppercase;color:#C2652A;font-weight:600}
h1{margin-top:48px;font-family:"Instrument Serif",serif;font-weight:400;font-style:italic;font-size:60px;line-height:1.05;max-width:900px}
ol{list-style:none;margin-top:48px;display:flex;flex-direction:column;gap:22px}
li{display:grid;grid-template-columns:72px 1fr;gap:18px;align-items:start}
.idx{font-family:"Instrument Serif",serif;font-size:34px;color:#C2652A;line-height:1.1}
p{font-size:30px;line-height:1.28;font-weight:500}
.proof{margin-top:auto;padding-top:28px;font-size:24px;line-height:1.35;color:#4A453E}
"""

CSS_ASK = """
@import url('https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@1&family=Outfit:wght@500;600;700&display=swap');
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1080px;height:1080px;overflow:hidden;background:#14161C;color:#F4F1EA;font-family:Outfit,sans-serif}
.slide{width:1080px;height:1080px;padding:72px 76px 64px;display:flex;flex-direction:column}
.top{display:flex;justify-content:space-between;align-items:center;font-size:18px;letter-spacing:.18em;text-transform:uppercase;color:#E8924A;font-weight:600}
.word{margin-top:70px;font-size:28px;letter-spacing:.2em;text-transform:uppercase;color:#A7A39A}
h1{font-family:"Instrument Serif",serif;font-weight:400;font-style:italic;font-size:150px;line-height:.85;margin-top:8px}
.body{margin-top:36px;max-width:820px;font-size:34px;line-height:1.3;font-weight:500;color:#F4F1EA}
.foot{margin-top:auto;display:flex;justify-content:space-between;align-items:flex-end;color:#C9C3B8;font-size:22px}
.name{color:#F4F1EA;font-weight:600}
"""


def page(css, body):
    return (
        "<!DOCTYPE html><html><head><meta charset='utf-8'>"
        f"<style>{css}</style></head><body>{body}</body></html>"
    )


def cover(post, num):
    body = f"""
<div class="slide">
  <div class="top"><span>{esc(post['eyebrow'])}</span><span class="n">{num} / 3</span></div>
  <h1>{headline_html(post['headline'], post['accent'])}</h1>
  <div class="grow"></div>
  <div class="stat"><div class="num">{esc(post['stat'])}</div><div class="label">{esc(post['stat_label'])}</div></div>
</div>"""
    return page(CSS_COVER, body)


def story(post, num):
    items = []
    for i, line in enumerate(post["lines"], 1):
        items.append(f"<li><div class='idx'>0{i}</div><p>{esc(line)}</p></li>")
    body = f"""
<div class="slide">
  <div class="top"><span>{esc(post['story_title'])}</span><span>{num} / 3</span></div>
  <h1>What actually changed.</h1>
  <ol>{''.join(items)}</ol>
  <div class="proof">{esc(post['proof'])}</div>
</div>"""
    return page(CSS_STORY, body)


def ask(post, num):
    body = f"""
<div class="slide">
  <div class="top"><span>Hitesh Dodiya</span><span>{num} / 3</span></div>
  <div class="word">Comment</div>
  <h1>AUTO</h1>
  <div class="body">{esc(post['ask'])}</div>
  <div class="foot"><div><div class="name">Hitesh Dodiya</div><div>AI automation for US teams</div></div><div>{SITE}</div></div>
</div>"""
    return page(CSS_ASK, body)


def main():
    assert len(POSTS) == 14, len(POSTS)
    batch_posts = []
    schedule = []
    pid = 1
    for i, post in enumerate(POSTS):
        day_index = i // 2
        day = START + datetime.timedelta(days=day_index)
        slot = "morning" if i % 2 == 0 else "afternoon"
        time = MORNING[day.weekday()] if slot == "morning" else AFTERNOON[day.weekday()]
        car_name = f"us-week-{i+1:02d}"
        temp = os.path.join(BASE, "carousel-routine", "temp", car_name)
        os.makedirs(temp, exist_ok=True)
        for name in os.listdir(temp):
            if name.startswith("slide-") and name.endswith(".html"):
                os.remove(os.path.join(temp, name))
        slides = [cover(post, "1"), story(post, "2"), ask(post, "3")]
        for n, html_doc in enumerate(slides, 1):
            with open(os.path.join(temp, f"slide-{n:02d}.html"), "w") as handle:
                handle.write(html_doc)
        batch_posts.append(
            {
                "day": day_index + 1,
                "date": day.isoformat(),
                "slot": slot,
                "time_ist": time,
                "topic": post["topic"],
                "caption": post["caption"].strip(),
                "carousel": car_name,
            }
        )
        print(f"HTML {i+1}/14 {car_name} {day.isoformat()} {time}")

    routine = os.path.join(BASE, "carousel-routine")
    for item in batch_posts:
        print(f"Render {item['carousel']}")
        subprocess.run(["node", "render.js", item["date"], item["carousel"]], cwd=routine, check=True)
        subprocess.run(["node", "render-pdf.js", item["date"], item["carousel"]], cwd=routine, check=True)
        pdf_dir = os.path.join(routine, "output", item["date"], item["carousel"])
        pdfs = sorted(
            os.path.join(pdf_dir, name) for name in os.listdir(pdf_dir) if name.endswith(".pdf")
        )
        if not pdfs:
            raise SystemExit(f"No PDF in {pdf_dir}")
        item["pdf"] = pdfs[0]
        day = datetime.date.fromisoformat(item["date"])
        schedule.append(
            {
                "id": pid,
                "type": "carousel",
                "date": day.strftime("%m/%d/%Y"),
                "time": item["time_ist"],
                "caption": item["caption"],
                "assetPath": item["pdf"],
                "title": item["topic"][:58].rstrip(" -,:"),
                "stream": "us-carousel-week",
                "label": f"{item['date']} {item['slot']} - {item['topic']}",
                "topic": item["topic"],
            }
        )
        pid += 1

    batch_path = os.path.join(BASE, "us_carousel_week_20261212.json")
    sched_path = os.path.join(BASE, "schedule_us_carousel_week.json")
    json.dump({"posts": batch_posts, "start": START.isoformat()}, open(batch_path, "w"), indent=2)
    payload = {
        "posts": schedule,
        "generated": datetime.date.today().isoformat(),
        "stream": "us-carousel-week",
        "startUrl": "https://www.linkedin.com/feed/",
        "audience": "US SaaS founders and ops leaders",
        "scheduleNote": (
            "7 days x 2 carousels (3 slides) on the personal feed, starting 2026-12-12. "
            "US AI automation. Times are IST, aimed at US Eastern morning and midday. "
            "Built from 28-day analytics: human stories beat news posts; comments were zero, so every post asks for AUTO."
        ),
        "sourceFile": os.path.basename(batch_path),
    }
    json.dump(payload, open(sched_path, "w"), indent=2)
    print(f"Wrote {sched_path} ({len(schedule)} posts)")
    for post in schedule:
        print(f"  #{post['id']:02d} {post['date']} {post['time']:>8} {post['topic']}")


if __name__ == "__main__":
    main()
