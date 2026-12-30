# 4. Forms, replies and load time

Some visitors have made up their minds and still get away. The page took too long, the form pried, or the reply came late. A new design cures none of these.

## Ask for less

Begin with a form of three fields:

1. A name, provided you will use it when you write.
2. One way to reach them. This is always needed, so pick the one you will truly use.
3. One question, provided the answer alters your first reply.

Any fourth field needs a named user and a moment when they use it.

Get these details right:

- Labels stay visible, and each field has the correct [`autocomplete` value](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/autocomplete).
- Next to the button, explain what you will do with the information and link to the privacy notice.
- Consent for marketing gets its own box, and that box starts unticked. The GDPR says that [a box ticked in advance is not consent](https://gdpr-info.eu/recitals/no-32/).
- The server repeats every check, because those in the browser [can be got round](https://design-system.service.gov.uk/patterns/validation/).
- Legal, financial and health details have no place in an open form.

In our example page the form sends to `/enquiry`. Nothing is there until you build it. Point the form at your own code or at a form service, and submit a trial entry. For something larger, with routing, scoring and chat, see [capturing leads from a website](https://hexpilotai.com/solutions/website-lead-capture-system).

**What about a phone number?** Show both, and give first place to the one that fits the situation. A person with a leaking ceiling will not be typing into boxes.

## Write the reply first

Before launch, have all four of these ready:

- **The thank-you page**, shown at once. It says who will reply, by what means and by when, and what to do in an emergency.
- **A confirmation**, sent within a minute. It puts the same promise in writing.
- **An alert**, sent within a minute to one named person. It holds the answers and the page they were sent from.
- **A personal reply**, sent inside the time you promised. It answers something, then asks one thing.

What becomes of a form that arrives on Friday at 9 pm? Monday morning is an acceptable answer as long as the page tells people so. When it is not acceptable, there are two routes: automation that lets a team [respond to enquiries inside a minute](https://hexpilotai.com/solutions/lead-capture-qualification), or [an AI receptionist to pick up in the evenings](https://hexpilotai.com/solutions/ai-receptionist-inbound-voice-agent).

Visits and calls need two reminders, one on the day before and one on the day itself. Make rescheduling simple in both. Many no-shows are people who felt awkward about cancelling.

Each channel has its own rules. On WhatsApp you need [opt-in, and approved templates once outside a 24-hour window](https://whatsappbusiness.com/policy/). For US text messages you need [registration with the carriers](https://hexpilotai.com/blog/a2p-10dlc-sms-registration-ai-agents). *General information, not legal advice. Checked December 2026.*

## Load time

Google defines "good" through its [Core Web Vitals](https://web.dev/articles/vitals). Three visits in four should meet each target, with computers and phones counted separately.

- **Largest Contentful Paint** is the wait for the main content. Good means 2.5 seconds or under. The usual culprits are scripts in the head, web fonts and an oversized main picture.
- **Interaction to Next Paint** is the wait after a tap. Good means 200 ms or under. The usual culprits are page-builder scripts, chat widgets and tag managers.
- **Cumulative Layout Shift** measures content moving about. Good means 0.1 or under. The usual culprits are banners that turn up late and pictures with no dimensions.

### Set a ceiling

No standard says this. It is what we suggest:

- First load of the full page: 500 KB
- Main picture: 100 KB, saved as AVIF or WebP
- Fonts: one file at most
- Scripts from outside companies: two

Our example page weighs roughly 8 KB in one file, and it has no scripts, fonts or images. Whatever you put in is your decision.

### What to do, in sequence

1. **Take things out.** Start with widgets no one uses, idle tags, video backgrounds and sliders.
2. **Make pictures smaller.** Save them at display size, and give each a `width` and `height`.
3. **Bring the main picture forward.** It must not be lazy-loaded. When it is the biggest thing on the screen, give it [`fetchpriority="high"`](https://web.dev/articles/fetch-priority).
4. **Hold everything else back.** Chat can wait for a tap, and analytics can wait until people can use the page.
5. **Only now look at hosting.**

### Measuring it fairly

- Any public page can be put through [PageSpeed Insights](https://pagespeed.web.dev/), which simulates a visit. You see figures from actual visitors only when there have been enough.
- New pages have no such figures. Take an ordinary phone, switch to mobile data and try it.
- Simulated scores wander. Do three and keep the middle one.

Do not chase 100. An 85 with your whole message on the page is worth more than a perfect score with nothing to say.

## Break it on purpose

| Do this | You want to see |
|---|---|
| Zoom to 200% on an old phone | Readable text and no scrolling sideways |
| Block JavaScript | A form that still works, or else a phone number |
| Fill one field in wrongly | A plain explanation, with the other answers still there |
| Double-press the button | A single enquiry |
| Turn the email service off | The enquiry stored all the same, and someone alerted |

It is the last of these that loses money. When email is the sole record, a week of enquiries can disappear and nobody hears a thing. Store it, then send the notice. That is easy to set up with [automation that retries after a failure](https://hexpilotai.com/solutions/workflow-automation).

Next: [following the source](05-following-the-source.md).
