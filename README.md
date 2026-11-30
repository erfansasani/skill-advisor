# Skill Advisor

An interactive Codex skill that helps you choose from the skills available to a project or task. It asks a focused question when the answer could change the recommendation, checks relevant skill instructions, and ranks the shortlist with a reason, a concrete contribution, and any prerequisites.

## Try it in Codex

For project-local use, place the `skill-advisor/` folder from this repository under `.agents/skills/` in your project. From the project, invoke `$skill-advisor` and give it your goal. See [Codex skill locations](https://learn.chatgpt.com/docs/build-skills#where-codex-loads-local-skills) for other scopes.

```text
$skill-advisor Which installed skills should I use for the login screen?
```

Skill Advisor may ask whether you want to design the screen, implement an existing design, or debug an existing implementation. Once it knows the goal, it identifies which skill can help with which part of the work. It uses the skill inventory exposed by the current environment and reports material gaps in coverage.

You can also ask in Persian.

```text
$skill-advisor برای طراحی صفحهٔ ورود این پروژه از کدوم اسکیل‌های نصب‌شده استفاده کنم؟
```

## Versions

| Version | Scope |
| --- | --- |
| `v0.1.0` | Guided clarification, installed-skill discovery, ranked recommendations, and revised recommendations after follow-up. |
| Future | On request, break a large project into parts, build a roadmap, and assign suitable skills to individual steps. |
