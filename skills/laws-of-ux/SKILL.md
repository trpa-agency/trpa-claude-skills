---
name: laws-of-ux
description: "Apply Laws of UX when designing, building, or reviewing any TRPA front end: dashboard, web map, form, landing page, or HTML tool. Use for layout, filter, navigation, and usability decisions, or a UX review."
---

# Laws of UX for TRPA front-end work

Turn UX principles into design decisions and checks for TRPA dashboards, web maps, forms, and single-file HTML tools. The laws are a lens for finding problems, not proof that a design works. Observed user behavior outranks every rule here.

Principle names follow the Laws of UX collection by Jon Yablonski (https://lawsofux.com). The site is licensed CC BY-NC-ND 4.0, so link to it and do not copy its text or artwork into a product. The guidance below is original.

## Scope

This skill decides structure, interaction, and emphasis. Other skills own the rest and win in their own area:

- Libraries and page patterns: `trpa-dashboard-stack`
- Color, type, and voice: `trpa-brand`, `trpa-eip-brand`, `tahoe-living-brand`, or `trpa-connecting-tahoe-brand`. LT Info embeds use `ltinfo-platform` styling instead
- Chart form and encoding: `dataviz`
- Accessibility: `trpa-accessibility`
- Pre-deploy checks: `trpa-dashboard-qa`

If one of these is not available, continue without it and say so in one line.

## Pick a mode

- **Build:** the user wants something made or changed. Follow the build workflow and apply the rules quietly.
- **Advise:** the user asks a design question, such as where a control should go, which control to use, or which of two layouts is better. Follow the advise workflow. Do not build or edit files unless asked.
- **Review:** the user wants a critique or asks why something feels hard to use. Follow the review workflow. Do not edit files unless asked.

## Build workflow

1. **Name the job.** Write down the primary audience, the one question or task the page serves, and what the user does next. Infer these from the request when possible. Ask one question only if the answer would change the layout.
2. **Rank the content.** Sort everything into primary (answers the main question), secondary (explains it), and on demand (detail, methods, raw data). Cut what fits nowhere.
3. **Choose the few laws that matter.** Use the page-type table below. Three to five is typical. Applying all 30 produces noise.
4. **Build** with the decision rules below.
5. **Check the rendered page** at phone and desktop widths. Run the main task from a cold load and count the decisions and clicks. Fix what fails before handing over.
6. **Report briefly.** Name only the design choices the user might question, each with its reason. Do not put law names in the interface or in code comments.

### Laws to start with, by page type

| Page type | Start with |
|---|---|
| Dashboard or indicator page | Selective Attention, Hick's Law, Proximity, Von Restorff, Doherty Threshold |
| Web map or parcel viewer | Jakob's Law, Fitts's Law, Cognitive Load, Tesler's Law, Doherty Threshold |
| Form, survey, or permit intake | Postel's Law, Tesler's Law, Chunking, Goal-Gradient, Peak-End Rule |
| Data table or QA review tool | Working Memory, Similarity, Fitts's Law, Flow |
| Landing page or story page | Von Restorff, Serial Position, Jakob's Law, Peak-End Rule |

## Decision rules

Numbers marked **default** are house starting points, not findings from the research. Change them when content or testing gives a reason.

### Reduce choices and mental work
*Hick's Law, Choice Overload, Cognitive Load, Working Memory, Miller's Law, Chunking, Occam's Razor, Pareto Principle*

- Load with a useful default view. The page should answer its main question before anyone touches a filter.
- Show the filters most people need, up to four (**default**), and put the rest behind a labeled "More filters" control. Show a count when hidden filters are active.
- Use a searchable combobox for long lists, roughly more than 10 options (**default**). Show two to five short options directly as a segmented control or radio group.
- Keep active filters visible near the results, with one action to reset them.
- Do not make people carry a value from one tab or screen to another. Put compared values side by side, and repeat units, dates, and labels where they are read.
- Label lines and areas directly when there is room, so readers do not have to decode a legend.
- Group long content under headings that say what is in the group.
- Remove an element if taking it away changes no decision the user makes.
- Never hide a caveat, data gap, or error to make a page look simpler.

### Show what belongs together
*Proximity, Common Region, Similarity, Uniform Connectedness, Prägnanz*

- Put a control next to the thing it changes. A filter for one chart sits in that chart's container. A filter for the whole page sits above everything it affects.
- Make space inside a group clearly smaller than the space between groups. Try spacing first, then a background or border. Avoid cards nested in cards.
- Give the same role the same look everywhere, and different roles different looks. Static text must not look clickable.
- Keep one color per data category across charts, maps, and tables.
- Connect related views: selecting a map feature highlights its table row and chart mark, and the reverse.

### Direct attention
*Selective Attention, Von Restorff Effect, Serial Position Effect, Aesthetic-Usability Effect*

- Use one primary button per view or task area. Everything else is outline or text.
- Reserve the accent color for the one thing that needs notice. If three things stand out, none do.
- Do not signal with color alone. Add text, shape, or position.
- Put the most important items first and the next most important last in navigation, KPI rows, and short lists. Keep natural order when there is one, such as dates.
- Keep critical messages away from anything that looks like a banner ad, and put errors beside the field or chart they describe.
- Polish can hide usability problems in testing. Judge whether people finish the task, not whether they like the look.

### Match what people already know
*Jakob's Law, Mental Model, Paradox of the Active User, Cognitive Bias*

- Use platform conventions: logo links home, search looks like search, links look like links, and map zoom, home, and legend behave as they do in other web maps.
- Match sibling pages in the same product before inventing a pattern. Change a convention only for a clear gain in the task.
- Use the audience's words. Public pages should not expose field names, layer names, or unexplained acronyms.
- Assume nobody reads instructions. Put short help at the point of need, and make empty states say what to do next.
- Treat defaults as influence. State the default year, area, and comparison baseline, and do not choose them to flatter a result.

### Make actions easy to hit
*Fitts's Law*

- Aim for 44 by 44 CSS pixels on touch controls. WCAG 2.2 AA sets a floor of 24 by 24, with exceptions. Measure the rendered size, because small component scales can fall short.
- Make the whole row, card, or label clickable when it has one action.
- Put an action near the content it affects. Separate destructive actions from common ones.
- On maps, give small points a larger hit tolerance, and offer a list or search as another way to select a feature.

### Respond quickly and visibly
*Doherty Threshold, Flow, Parkinson's Law*

- Acknowledge every action right away with a pressed, selected, or loading state, and aim to finish common interactions within 400 milliseconds.
- When a service query takes longer, keep the page usable, show loading in the affected panel only, and hold its size so the layout does not jump.
- Cache or preaggregate before adding a loading animation. Debounce text search and map-extent queries, and cancel stale requests so an old response cannot replace a newer one.
- Preserve filters, scroll position, and selections when people switch tabs or go back. Put shareable, non-sensitive view state in the URL.
- Prefill known values and avoid unnecessary steps. Do not interrupt a working user with a modal.
- Never add false delays or countdown pressure.

### Put complexity in the system
*Tesler's Law, Postel's Law*

- Do the work for the user: join the data, convert the units, and look up the parcel from an address.
- Accept reasonable input variations, such as a parcel number with or without dashes and stray spaces. Normalize to one strict format before querying or saving, and show how the input was read.
- Do not guess when input is ambiguous. Offer the matches.
- Some complexity is real. If a regulation has three conditions, show all three clearly.

### Support progress and endings
*Goal-Gradient Effect, Zeigarnik Effect, Peak-End Rule*

- Show honest progress in multistep tasks. Save drafts and let people resume.
- Find the most frustrating moment, often an error, an empty result, or a slow query, and fix it before polishing anything else.
- End clearly: say what happened, what comes next, and give a way to download, share, or get help.
- Error messages state what went wrong and how to fix it, and they keep what the user entered.

## Common misuses

- **"Menus can only have seven items."** Miller's work concerns recall, not items visible on screen. Later research puts working memory nearer four chunks. Use it to argue against making people remember, not to cap a list.
- **"Fewer options is always better."** Hick's Law fits choices among familiar, comparable options. It does not describe scanning a long unfamiliar list, where order, grouping, and search matter more. Evidence for choice overload is mixed.
- **"Three clicks maximum."** This is not one of the laws. Clear steps beat few steps.
- **"Unfinished tasks stick in memory."** Evidence for the Zeigarnik Effect is weak. Do not use it to justify nagging.
- **Dark patterns.** Do not use these principles for fake urgency, guilt, hidden costs, or a hard-to-find exit.

## When rules conflict

Use this order: accurate and honest content, accessibility, finishing the main task, consistency with the rest of the product, speed, then visual polish.

- **Simplicity against expert speed:** serve the primary audience by default and keep advanced controls one step away. Staff tools used daily can be denser than public pages.
- **Convention against a better idea:** keep the convention unless there is evidence for the new pattern.
- **Emphasis against neutrality:** public agency pages may highlight a result, but not at the cost of scale, context, or uncertainty.

## Advise workflow

The user asked one question. Answer it and stop, because every extra suggestion is a decision they did not ask to make and it buries the answer.

1. Read enough of the page or description to know what the element in question affects.
2. Give the recommendation in the first sentence or two.
3. Give the reasons that decided it, and name the one or two alternatives a reasonable person would pick, each with why not.
4. Add only what the recommendation needs to work: something that would break, mislead, or look broken if the user followed the advice as given. A filter that leaves one chart unchanged is an example. Leave out other improvements to the page, however good. If one seems important, offer it in a single closing line.
5. Keep the reply to roughly 300 words (**default**) unless the user asks for more depth. Include a snippet only when it shows the placement better than a sentence would.

## Review workflow

1. Establish the audience and main task. State the assumption if it was not given.
2. Look at the working page when possible, at phone and desktop widths, and run the main task. If only code or a screenshot is available, say what could not be checked, such as speed, focus, or hover.
3. Record problems a user would hit. Start from the problem, then name the principle that explains it. Do not go through the list looking for violations.
4. Rate each finding:
   - **High:** blocks the task or misleads the user
   - **Medium:** slows people down or causes avoidable errors
   - **Low:** polish
5. Give a specific fix that can be built with the current stack.

Report in this format, highest severity first, with at most eight findings and one problem per row. A short list gets fixed and a long one gets skimmed, so the cap is what gets the important problems fixed. When more than eight turn up, keep the eight that most affect the main task. Do not start a second list for the rest, and do not fold separate problems into one row to make room. Use the **Left out** line to say how many remain.

```markdown
## UX review: page name
Audience and task: ...
Checked: live page, code, or screenshot, and widths. Not checked: ...

**Biggest problem:** one sentence

| Severity | What happens to the user | Where | Principle | Fix |
|---|---|---|---|---|

**Keep:** what works and should survive the changes
**Test with users:** the one or two calls that need evidence
**Left out:** how many smaller issues are not listed, with an offer to list them, or "none"
```

Example finding:

| Severity | What happens to the user | Where | Principle | Fix |
|---|---|---|---|---|
| High | Changes the year and thinks the map updated, but only the chart did | Year filter above both | Proximity | Move the filter into the chart container, or apply it to both |

Separate what was observed from what is predicted. A review is expert judgment, not a usability test, so do not claim a change will raise completion or satisfaction by a given amount.
