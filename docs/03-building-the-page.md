# 3. Building the page: landing page structure, section by section

Visitors bring a string of doubts, and they come in a fairly predictable sequence. Deal with one per section and the page arranges itself. All seven sections are in our [evening class page](../examples/evening-class-page.html), with notes in the code. Keep it open while you read.

## The seven sections at a glance

1. **The offer.** "What is this? Is it meant for me?" Always include it.
2. **The facts that decide.** "How much, where and when?" Drop it if section 1 has room for them.
3. **The fit.** "Do they know what it is like for me?" Drop it for a very simple offer.
4. **The steps.** "What happens to me if I say yes?" Drop it for a straightforward purchase.
5. **The proof.** "Why should I trust you?" Drop it until you have something true to show.
6. **The questions.** "But what if...?" Drop it if there are none.
7. **The action.** "Where do I begin?" Always include it.

How long should it be? As long as the decision needs. For a free class, 1, 2 and 7 may do. A lengthy course calls for the full set. Readers forgive length. They do not forgive filler.

## 1. The offer

The headline, a supporting line and the button should all be in view on a small phone before any scrolling. Use an actual phone to check, as the browser's bars eat into the screen.

Pictures are not compulsory. Include one that shows the person or the thing. Models grinning at a laptop tell nobody anything, and they take time to load.

At the top, have your name and a phone number, nothing else. Leaving out the menu is the single point on which a landing page goes against normal website practice. The footer should still link to your terms and privacy notice, in small type, and show an address, because people check there.

## 2. The facts that decide

List three to five: what is included, where, how long, which dates, what price. If the price moves, show the range and the reason:

> Between 90 and 160. The number of rooms decides it, and you will have the exact figure before you commit.

People will still wonder about a price you leave out. They will just ask by phone, or look at a rival's page.

## 3. The fit

Take three phrases from the [hopes and fears you gathered](02-finding-the-words.md) and turn them into three short lines about the visitor. Add a line on who would be better off elsewhere.

Describe, and do not dramatise. "Your mind goes blank when someone replies" makes people nod. "Sick of being a failure?" makes them leave.

## 4. The steps

Three or four, numbered, with the person who acts named first:

1. You fill in the form.
2. We send a text within one working day to fix a time.
3. We speak for 20 minutes.
4. You choose what to do.

An anxious visitor gains more from this than from any trust badge. Writing it has a side benefit: you need to have a process to describe.

## 5. The proof

Some kinds persuade more than others. The strongest is first:

| Kind | Before you use it |
|---|---|
| Work people can examine, such as a demo, a sample or photos | Get the client's permission |
| A real person, named, with a real qualification | Add their register or licence number if one exists |
| A quote with context and a full name | Have permission in writing, and keep the meaning intact |
| A count, such as jobs finished | Be able to produce the record |
| Client logos | Have permission in writing |
| "Trusted by hundreds" | Leave it out |

Put each item next to the claim it backs up. Praise for good timekeeping sits beside your promise on time.

## 6. The questions

Which five questions truly hold people back? Answer those in two sentences apiece. Do not dodge the uncomfortable ones, such as extra costs, cancelling, refunds, or what you do when it fails.

Our example relies on the browser's built-in `<details>` element, which responds to the keyboard and involves no script. Some visitors never open one, so nothing vital should be tucked inside.

## 7. The action

Head the form with the offer itself: "Reserve your free placement call". Request the minimum. Fields and replies have [a chapter to themselves](04-forms-replies-and-load-time.md).

On a long page, show the button again after the second and fifth sections. Its wording never varies, so nobody mistakes it for a different action.

## Laying it out

- Phones get one column. Under about 600 pixels wide, facts stack and do not sit side by side.
- Text is 16 pixels or larger, and lines stay below about 75 characters.
- The button owns the strong colour. Spread it around and nothing stands out.
- White space separates sections better than a box round each.
- Someone who reads nothing but the headings should still get the message.

## Accessibility from day one

Our example already meets these points. Fixing them later costs far more, so take care not to undo them.

- **A single `h1`, with an `h2` per section.** People using screen readers jump between headings.
- **Contrast of [4.5:1 or better](https://webaim.org/resources/contrastchecker/) for text.** Faint grey writing is [the fault WebAIM meets most often](https://webaim.org/projects/million/).
- **An outline you can see on the focused item.** Without it, keyboard users are lost.
- **True labels for fields.** Placeholder text disappears once typing begins.
- **No motion if the device requests none.** It can make people unwell.
- **Words as HTML, not as part of a picture.** That lets them be translated, enlarged and read aloud.

US readers who want the legal background can turn to our [WCAG guide written for small firms](https://hexpilotai.com/blog/ada-website-accessibility-wcag-small-business).

## Adapting the example

- **[Heating and cooling engineers](https://hexpilotai.com/industries/hvac).** Work on the facts: call-out fee, hours and area. Put tap-to-call ahead of the form.
- **[Gyms](https://hexpilotai.com/industries/gyms-fitness).** Work on the fit, since many people fret that they have "never been in a gym". The action is a trial session, and the coach is named.
- **[Law firms](https://hexpilotai.com/industries/law-firms).** Work on the steps and the price of a first meeting. The action is a call, or a brief form that does not ask about the case.

## Text first, looks second

Drop your words into the example and leave its styling as it is. Now read the page on your phone. Words that fail to convince in plain dress will not be saved by colour. Words that do convince mean most of the work is behind you. We follow the same sequence on bigger jobs, as [how we work](https://hexpilotai.com/process) explains.

Next: [forms, replies and load time](04-forms-replies-and-load-time.md).
