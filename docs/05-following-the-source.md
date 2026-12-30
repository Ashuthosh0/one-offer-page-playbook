# 5. Following the source: tracking a landing page

The aim is modest: find out which links send you people who end up buying. A way of naming links, a single event and an extra column in your list of leads will do it. Ten tags will not do it better.

## Begin with what you want to know

- **Is the page working?** Count visits and saved enquiries.
- **Which link does best?** Put a label on every link.
- **Which link sends good customers?** Save the label with each lead and add the outcome later.
- **Where do readers give up?** Record a handful of clicks or scroll points, and switch them off after a while.

Gather what answers your question and no more. An extra tag costs speed, brings another privacy duty and produces one more figure to disagree over.

## A naming rule for links

Analytics software picks up campaign labels from the address of the page. The main ones are source, medium and campaign name, and Google explains [what each parameter is for](https://support.google.com/analytics/answer/10917952). Here is a scheme that will not turn messy:

- **Source** is who sent the visitor: `van`, `rotary-club`, `newsletter`.
- **Medium** is the type of link: `qr`, `email`, `paid`, `social`, `partner`.
- **Campaign** is the offer plus the month: `spanish-beginners-2027-01`.
- **Content** tells versions apart when you have more than one: `poster-a`, `photo`, `button`.

And some house rules:

- Use small letters, hyphens and no spaces. Many reports will count `Email` and `email` separately.
- Hold all the labels in one list that everybody can see. Last-minute inventions cause the mess.
- Leave links within your own site unlabelled, or the real source is wiped over.
- Names and email addresses never go in a link.
- Printed items carry a short address that forwards to the labelled one. The destination can then change after the print run.

## Save the label with the lead

Visits live in analytics. Money lives in your list of leads. The label is what connects them, and it gets there like this:

1. The page looks at its own address and picks out the labels.
2. Hidden fields in the form take a copy.
3. On the server they are trimmed, cut to a maximum length and saved beside the enquiry.
4. Later, a person marks that row won or lost.

You could now discover, for example, that partners send half of your enquiries and most of your sales. By this stage a spreadsheet may be struggling. [CRM records that update themselves](https://hexpilotai.com/blog/crm-pipeline-automation-stale-deals-forecast) help keep outcomes truthful.

## Count one event, once

A conversion happens when the server says the enquiry is saved. The thank-you page is the usual place to record it. Google Analytics 4 [recommends the name `generate_lead`](https://developers.google.com/analytics/devguides/collection/ga4/reference/events), and you then set it as a [key event](https://support.google.com/analytics/answer/9267568).

- **Best:** the thank-you page, a single time for each enquiry saved.
- **Acceptable:** every view of the thank-you page, although reloads get counted.
- **Poor:** the click on the button, which also counts bots, double clicks and errors.

Calls are a separate count. Tapping a phone link tells you that someone meant to ring, not that you spoke. When calls are important, give the page a number of its own or check the phone company's log every week. No tracking brings back an unanswered call, and we have looked at [the price of missed ones](https://hexpilotai.com/blog/missed-calls-cost-clinics-ai-receptionist).

## Privacy

*General information, not legal advice. Checked December 2026.*

- Phone numbers, emails and names stay out of analytics, page addresses included. [Google does not allow them](https://support.google.com/analytics/answer/6366371).
- In places where analytics cookies need consent by law, the tag waits for a yes. Refusing must be as simple as agreeing.
- The privacy notice lists the tools you use.
- For India, prepare for [duties on notice and consent in the DPDP Act](https://prsindia.org/billtrack/digital-personal-data-protection-bill-2023). We set them beside the other rules in our [summary of Indian data and messaging law](https://hexpilotai.com/blog/trai-dlt-dpdp-compliance-ai-calls-sms-whatsapp).

Analytics never sees those who refuse, but your list of leads does. Take totals from the list, and turn to analytics only to set one link against another.

## Reading the results

**Hypothetical example** covering a month:

| Where from | Visits | Enquiries | Rate | Bookings | Buyers | Spent | Spent per buyer |
|---|---|---|---|---|---|---|---|
| Paid social | 900 | 27 | 3.0% | 6 | 1 | 450 | 450 |
| Newsletter | 420 | 21 | 5.0% | 14 | 6 | 40 | 7 |
| Poster code | 260 | 5 | 1.9% | 2 | 1 | 180 | 180 |
| Partner site | 150 | 9 | 6.0% | 7 | 4 | 0 | 0 |

Paid social leads on visits, and on enquiries too. Count buyers and it shares last place with the poster. You cannot prove anything from a single month and a single buyer. You can see what deserves watching, and that the partner deserves a thank-you now.

To judge the page, stay within one source. A rate that climbs on the day of your newsletter reflects a different crowd, not a better page.

## Try it before the link goes out

- [ ] Every labelled link has been opened in a private window and used to send a trial entry
- [ ] The lead's record shows the label
- [ ] One event was recorded, and reloading did not add another
- [ ] A form that failed recorded nothing
- [ ] With cookies refused, the tag stayed off and the form still went through
- [ ] The trial entries have been deleted

## A weekly habit

Ten minutes is plenty. Check where enquiries came from, how fast the first reply went out, and what became of the leads from two to four weeks back. Then decide what you will change. A month of "nothing" means you can check less often. If a few of you rely on these figures, a [live dashboard you can share](https://hexpilotai.com/solutions/live-analytics-dashboard) spares the emails.

Next: [learning from changes](06-learning-from-changes.md).
