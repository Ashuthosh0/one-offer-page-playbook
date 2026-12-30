# 6. Learning from changes: A/B tests and what to do without them

In an A/B test, similar visitors see one of two versions during the same period, and you compare how each did. Nothing shows the effect of a change better, if the traffic is there. On most small sites it is not. Work out which group you are in, then follow the matching half of this chapter.

## Check your traffic first

Three figures go in: how many visitors the page has per month, its conversion rate now, and the smallest gain you would care about.

```bash
python examples/split-test-planner.py plan --rate 0.04 --lift 0.25 --visitors 3000
```

```
To tell 4.00% from 5.00% you need 6,745 people per version (13,490 altogether)
With 3,000 visitors a month, allow about 20 weeks
Advice: skip the test, it would take too long. Repair obvious faults, then compare before with after.
Even 8 weeks would only reveal a lift of roughly 40% or larger.
```

The [planner](../examples/split-test-planner.py) applies the usual formula for two proportions, at 5% significance and 80% power. What does that mean? Where the versions are truly equal, about 1 test in 20 will mislead you. Where the gain is real, about 4 tests in 5 will find it. [Evan Miller's online calculator](https://www.evanmiller.org/ab-testing/sample-size.html) is a good cross-check. Its formula differs a little, and so will its answers.

- **Less than 2 weeks:** go ahead, but keep it running for two whole weeks so that weekends and weekdays are both included.
- **From 2 to 8 weeks:** go ahead.
- **More than 8 weeks:** leave it, and use the methods in the next section.

The eight-week line is only a rule of thumb. Past that point your own edits, public holidays and the time of year blur what you see.

## Without enough visitors

Improvement is still possible. What you lose is the power to measure a small gain.

- **Repair what is plainly wrong.** Use a checklist to find missing prices, forms that fail and slow loading.
- **Sit with five people while they use it.** An hour shows you where they get confused.
- **Question those who got in touch.** On the first call, find out what almost put them off.
- **Question those who did not.** For one week, put a one-line question on the page. It brings missing facts to light.
- **Make one bold change** and set a month before it against a month after. You will see only large effects.

That last method needs care. Do not change your sources, look at one source at a time, keep clear of holiday weeks, and note anything else that altered. What you get is a clue, not proof.

Fresh eyes are useful as well. A [structured audit of your conversions](https://hexpilotai.com/solutions/website-conversion-audit) works at any level of traffic. Much of it you can do alone with our article on [the reasons visitors leave without acting](https://hexpilotai.com/blog/why-website-visitors-dont-convert-audit).

## With enough visitors

### 1. Commit to it on paper

Fill in a row of the [change diary](../templates/change-diary.csv) before the start. It should hold:

- the change, and your reason for thinking it will help
- one main measure, and no second
- how many visitors each version needs
- the day it finishes
- your response to each outcome, whether it wins, loses or stays unclear

### 2. Pick a change with some weight

**Worth a test:** what you are offering, showing or hiding the price, a headline built on another benefit, leading with the call or with the form, eight fields against three.

**Seldom worth it:** the style of icons, the order of fields, one swapped word in the headline, rounder corners, the button's colour.

The larger the effect, the fewer visitors it takes to see it. That is why small sites should go for large differences.

### 3. Keep it fair

- Chance decides who sees which version, and people keep the one they were given.
- The two run side by side in time.
- The rest of the page is left alone.
- Each version has been checked on a phone and is recording conversions.
- An even split that turns out 60 to 40 means a fault. Stop and find it.

### 4. Leave it alone until the end

If you look every day and stop the moment it says "significant", you will be fooled far more often than 1 time in 20. The reasons are in [Evan Miller's article on the subject](https://www.evanmiller.org/how-not-to-run-an-ab-test.html). An early look is for spotting faults. It is not for choosing a winner.

### 5. Interpret what you got

```bash
python examples/split-test-planner.py read --a 120/3000 --b 156/3000
```

```
Version A 4.00%, version B 5.20%, gap +1.20 points
The true gap is probably from +0.14 to +2.26 points (95% interval, p = 0.027)
Luck alone is an unlikely cause, provided you set the sample size beforehand.
```

Spend more time on the interval than on the last line. This gain might be very small or very big, so "30% more leads" is not a promise to take to your manager.

- **All of the interval is above zero.** B is likely the better one. Switch to it, and look again after a month.
- **All of it is below zero.** B is likely the worse one. Stay with A and note what you learned.
- **Zero falls inside it.** You have no answer. Stay with whichever is cheaper or simpler.

Follow the leads further, too. More forms with the same number of bookings is not a win for B. Keep outcomes beside the source in your [CRM](https://hexpilotai.com/solutions/crm-pipeline-automation) and you will be able to tell.

## Keeping Google happy

Google has published guidance on [running tests without hurting your search results](https://developers.google.com/search/docs/crawling-indexing/website-testing). In short:

- Its crawler should be shown the same as people are.
- Versions at different addresses need `rel="canonical"`.
- Redirects should be the temporary kind (302).
- Once you know the answer, the test comes down.

## The reply can be tested too

No designer is needed for this, and it frequently counts for more than the page. Try mornings against evenings, two reminders against one, or a text first against a call first. Swap from day to day over a month. With so few cases, only wide gaps mean anything. You will find suggestions in our article on [responding to leads in 60 seconds](https://hexpilotai.com/blog/speed-to-lead-60-second-response-ai).

## Your first 13 weeks

1. **Weeks 1 to 2.** Put a simple page live, using the list of [checks before you share](../templates/before-you-share.md).
2. **Weeks 3 to 4.** Observe five people using it, and mend whatever puzzles them.
3. **Weeks 5 to 8.** Leave everything as it is and gather a clean baseline.
4. **Week 9.** Feed your true rate to the planner.
5. **Weeks 10 to 13.** Try one bold change, as a test or as a before-and-after comparison.

Do not drop weeks 3 and 4. They are the cheapest part, with no statistics involved.

Return to the [list of chapters](../README.md#what-is-inside).
