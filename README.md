# Skill Advisor

![Skill Advisor banner showing Discover, Review, and Approve](docs/assets/skill-advisor-banner.svg)

An interactive Codex skill that helps you choose from the skills available to a project or task. It asks a focused question when the answer could change the recommendation, checks relevant skill instructions, and ranks the shortlist with a reason, a concrete contribution, and any prerequisites. It can also build a project roadmap and assign skills to its steps on request.

## Try it in Codex

For project-local use, place the `skill-advisor/` folder from this repository under `.agents/skills/` in your project. From the project, invoke `$skill-advisor` and give it your goal. See [Codex skill locations](https://learn.chatgpt.com/docs/build-skills#where-codex-loads-local-skills) for other scopes.

```text
$skill-advisor Which installed skills should I use for the login screen?
```

Skill Advisor may ask whether you want to design the screen, implement an existing design, or debug an existing implementation. Once it knows the goal, it identifies which skill can help with which part of the work. It uses the skill inventory exposed by the current environment and reports material gaps in coverage.

For a multi-step project, ask for a roadmap.

```text
$skill-advisor Build a roadmap for a dashboard with a design, a React implementation, and UI testing. Map each step to an available skill and show which steps can run in parallel.
```

The roadmap gives each step a deliverable, dependencies, a skill assignment where one fits, and a completion check. You can request a handoff for a particular step to get its inputs, constraints, and expected output.

You can also ask in Persian.

```text
$skill-advisor برای طراحی صفحهٔ ورود این پروژه از کدوم اسکیل‌های نصب‌شده استفاده کنم؟
```

## Versions

| Version | Scope |
| --- | --- |
| `v0.1.0` | Guided clarification, installed-skill discovery, ranked recommendations, and revised recommendations after follow-up. |
| `v0.2.0` | On-demand project roadmaps, dependency-aware ordering, skill assignments, and step handoffs. |

## Review installed updates

Ask `$skill-advisor Check my installed skills for updates`. The advisor reports recorded origins, installed and suggested stable versions, and changes relevant to each skill. Coverage depends on available installer records and provider access. A missing baseline, a fork, or local edits require manual review. Applying a reviewed target requires separate, target-specific consent and a provider with verified rollback support.

Open [the offline interactive demo](docs/skill-advisor-demo.html) by downloading the HTML file and opening it in a browser. Its inventory and approval outcomes are simulated. For a repeatable browser check, run `python tests/demo_smoke.py` with Playwright and Chromium installed.

For a manually managed Linux installation, the bundled updater can apply a reviewed local snapshot after exact approval. It stages a copy, checks it again, exchanges the directories atomically, and restores the previous directory if verification fails. See [update review](skill-advisor/references/update-review.md) for provenance requirements and supported installations. Run the filesystem fixtures with `python -m unittest discover -s tests`.
