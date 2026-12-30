# The One-Offer Page Playbook: Landing Pages That Get a Reply

A landing page asks a visitor to do a single thing. This playbook helps you decide if you need one, find the words, arrange the sections, keep the page quick, and judge changes honestly with whatever traffic you have. Business owners, marketers and developers can all use it. The files include an HTML page to adapt, a planner for the copy, a list of pre-launch checks and a script that works out how large a test must be.

It is looked after by [HexPilot AI](https://hexpilotai.com). We build [landing pages that come with the follow-up attached](https://hexpilotai.com/solutions/landing-page-design), and we do not run ads. Where paid traffic is mentioned, it is simply one more route by which your visitors might arrive.

## What is inside

**Six chapters**

- [1. Choosing the destination](docs/01-choosing-the-destination.md): home page, service page or landing page for this link?
- [2. Finding the words](docs/02-finding-the-words.md): the promise, the person it is for, and how to put it.
- [3. Building the page](docs/03-building-the-page.md): which sections to include, and their sequence.
- [4. Forms, replies and load time](docs/04-forms-replies-and-load-time.md): keeping people who have all but decided.
- [5. Following the source](docs/05-following-the-source.md): linking real enquiries to the place they came from.
- [6. Learning from changes](docs/06-learning-from-changes.md): whether an A/B test is possible, and the alternatives.

**Five files to use**

| Take this | When |
|---|---|
| [Page copy planner](templates/page-copy-planner.md) | You are about to write. Complete it, then move the text to the page |
| [Before you share](templates/before-you-share.md) | The page is built and the link has not gone out |
| [Change diary](templates/change-diary.csv) | You want to alter something. Each row holds one change and the decision you agreed beforehand |
| [Evening class page](examples/evening-class-page.html) | You need a start. It is accessible, sits in one HTML file, and loads no trackers or outside files |
| [Split test planner](examples/split-test-planner.py) | You are considering an A/B test, or have a result to interpret |

Any browser will open `examples/evening-class-page.html` directly.

## Do you need one at all?

Look for three things together:

- **An offer you can point at.** An event, a demo, an assessment or a course would all qualify.
- **A link in your hands.** You choose where the advert, social profile, partner site, QR code or email sends people.
- **A quick answer waiting.** Somebody gets back to those who respond without delay.

Someone comparing several services, or searching for your business by name, is better served by a strong service page or home page. And if the choice is five flimsy landing pages or a single good service page, take the service page.

## Principles we stick to

1. **Keep to one.** One audience, one offer, one action. Give another offer its own page.
2. **Echo the link.** A poster promising a "free hearing check" needs a headline that says the same.
3. **Settle three things on the first screen.** What is this? Is it meant for me? What should I do?
4. **Turn some people away.** Naming who should not apply spares everyone's time.
5. **Prefer facts to praise.** Use names, places, dates and the price.
6. **Prove only what is true.** People should be able to check it. Made-up reviews, figures and countdowns are out.
7. **Travel light.** Stick to one compressed image, and leave out sliders and self-starting videos.
8. **Set the test before the change.** Say how you will judge it while you are still neutral.

## From link to outcome

```mermaid
flowchart LR
  A1[QR code] --> L
  A2[Email] --> L
  A3[Advert or social] --> L
  A4[Partner's site] --> L
  L[Page with a single offer] --> D{Ready to act?}
  D -->|Ready| C[Call or brief form]
  D -->|Not sure yet| E[Details, evidence, answers]
  E --> C
  D -->|Wrong fit| G[Goes away, no harm done]
  C --> K[Page that says thanks]
  C --> N[Someone replies]
  N --> Z[Sale, booking or definite no]
```

Your page stops at the form. Your result comes later. Given the choice, take 15 forms that lead to 6 bookings over 40 that lead to 2.

## The traffic a test demands

These totals come from the [split test planner](examples/split-test-planner.py). They cover both versions together, at 5% significance and 80% power.

| Conversion rate now | Visitors to spot a 25% lift | A 50% lift | A 100% lift |
|---|---|---|---|
| 2% | 27,618 | 7,652 | 2,282 |
| 4% | 13,490 | 3,726 | 1,106 |
| 8% | 6,426 | 1,764 | 516 |

The tests that fill marketing articles are out of reach for most small businesses. Our chapter on [learning from changes](docs/06-learning-from-changes.md) sets out other methods.

## Faults we would fix first

- **The headline talks about the company.** Visitors wonder if they took a wrong turn. *Talk about the offer.*
- **The whole site menu is on show.** That is eight exits before anyone has read a word. *Keep the logo, a phone number and one button.*
- **The price comes out only on a call.** People grow suspicious. *Print it, or give a truthful range.*
- **The form wants ten answers.** They leave. *Ask for a name, a single contact and one question that helps.*
- **Nobody knew the page was live.** The answer arrives after three days. *Set an alert and name the person who owns it.*
- **The offer finished and the page stayed up.** Visitors are irritated. *Diarise the end date and prepare a redirect.*

## More to read

On our site:

- [The cost of sending campaign clicks to a home page, worked through](https://hexpilotai.com/blog/landing-page-vs-homepage-paid-ads-conversion)
- [Making chat, forms and the first reply work as one](https://hexpilotai.com/blog/website-lead-capture-forms-chat-follow-up)
- [How to reply to a lead in under a minute](https://hexpilotai.com/blog/speed-to-lead-60-second-response-ai)
- [Why visitors go away: a method for finding out](https://hexpilotai.com/blog/why-website-visitors-dont-convert-audit)
- [Web accessibility, explained simply](https://hexpilotai.com/blog/ada-website-accessibility-wcag-small-business)
- [Outreach messages people want to click](https://hexpilotai.com/blog/ai-sales-outreach-personalised-email-linkedin)

On other sites:

- [Evan Miller on how not to run an A/B test](https://www.evanmiller.org/how-not-to-run-an-ab-test.html). We know of no clearer short piece on this
- [Plain language guides from Digital.gov](https://digital.gov/guides/plain-language)
- [Core Web Vitals explained by web.dev](https://web.dev/articles/vitals)

**Notes for particular trades:** [restaurants](https://hexpilotai.com/industries/restaurants), [property](https://hexpilotai.com/industries/real-estate), [coaching](https://hexpilotai.com/industries/education-coaching), [gyms and fitness](https://hexpilotai.com/industries/gyms-fitness) and [dentists](https://hexpilotai.com/industries/dental-clinics).

## The people behind this

HexPilot AI is an automation agency. We are based in India and have clients worldwide. With the planner and the HTML page you can go live on your own. Should you want a hand with the follow-up or the page, [contact us](https://hexpilotai.com/contact).

## Found a mistake?

Please open an issue and link to your source. We particularly want to hear about statistical errors and about accessibility problems in the example page. Legal references and vendor behaviour were last checked in December 2026.

## Licence

MIT covers the code. CC BY 4.0 covers templates and text. Read [LICENSE.md](LICENSE.md) for the terms.
