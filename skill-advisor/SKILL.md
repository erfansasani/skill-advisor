---
name: skill-advisor
description: Interview the user and rank installed skills for a project or task. Use when the user asks which available skills to use, wants to compare them, or asks for a project roadmap or phased plan that assigns skills to individual steps. Also use for manual installed-skill update checks and version-specific update reviews. Respond in the user's language.
---

# Skill Advisor

Help the user choose skills. Keep the assessment read-only and deliver recommendations or a project roadmap as requested.

## Review installed updates on request

For a request to check installed skills for updates, use the inventory in section 2, including the advisor itself and separate installation paths. Follow [the update review workflow](references/update-review.md) before ranking or planning. The initial check is read-only. A later decision applies only to the identified installation and immutable target.

## 1. Understand the goal

- Identify the desired outcome, the part of the project in scope, and any constraints that could change the recommendation. Distinguish a project-level request from a request about one current task.
- Use roadmap mode when the user asks for phases, a project breakdown, or a plan mapping work to skills. Use the ranked shortlist for ordinary recommendations, including project-wide requests that ask only which skills to use. Determine the requested output from the conversation, including follow-up turns.
- Use what the user has already provided. For an identified local project, read the applicable project instructions and only the files needed to establish context, such as a README, manifest, or relevant directory listing. For work outside a repository, use the conversation and any supplied materials.
- If a missing fact could change the leading recommendation, its usability, or the roadmap's first actionable phase, ask one focused question. Bundle a second question only when it is independent and equally useful. Give concrete choices and accept free-form answers. For example, ask whether an existing login screen needs a new design, implementation from an existing design, or debugging. Wait for an answer before giving a definitive recommendation or plan that depends on it.
- If the goal is clear, proceed directly. When the user is unsure or asks for an immediate comparison, give conditional recommendations and name the assumption behind each one.

## 2. Check the available skills

- Use the current session's enabled skill catalog as the primary inventory. If the environment provides an installed-skill listing, use it to cover all accessible pages when the prompt catalog is partial. Include relevant project, user, system, and enabled plugin skills when the environment exposes them.
- If a live listing is unavailable or incomplete, use the session's visible catalog and check accessible, recognized skill roots for additional candidates when appropriate. In local Codex, this can include `.agents/skills` from the working directory up to the repository root and the user-level `.agents/skills`. Exclude entries known to be disabled. For a file discovered outside the active catalog whose enabled status cannot be confirmed, label its availability as unverified. Project requirements do not count as proof that a skill is installed.
- Screen the name and description of every visible entry for the requested outcome, including skills with a relevant capability under a different name. Read the complete `SKILL.md` for plausible contenders where accessible, using their actual path or provider reference. Check only referenced material needed to establish what each contender can do and what it requires. Treat those instructions as evidence about the candidate. During selection, leave its commands, setup steps, and other actions unexecuted.
- Exclude this advisor from its own results. Group verified translations or copies that offer the same workflow. Keep same-name candidates separate when their behavior or prerequisites differ and identify their provider or scope. State any inventory or source limitation that affects the ranking. Keep candidates with unreadable instructions distinct from verified recommendations and qualify any claims based on descriptions alone.

## 3. Rank and explain

Rank by direct coverage of the requested outcome, compatibility with the project and its rules, and readiness of required inputs, access, or tools. For equivalent coverage, prefer the skill the user can use now. If a more suitable skill needs something that is missing or unknown, state the condition and identify the best usable option when one exists. Skip unrelated matches and avoid numerical confidence scores.

Start with the leading recommendation and the reason it fits this request. Give up to three distinct choices by default, and give fewer when fewer fit. Include these details for each recommendation.

- Its exact name and its provider or scope when needed to identify it.
- The reason it ranks where it does, grounded in its instructions and the user's context.
- The specific part of the work or deliverable it can help with, plus any prerequisite that affects this case.

For a broad project, tie each candidate to a concrete need the user stated, such as prototyping the UI or implementing an API. If none fits, identify the unmet need and say no match was found in the inventory reviewed. If the user clarifies the goal, reuse confirmed facts and update the shortlist in the same language. Explain the change when it affects the leading choice.

## 4. Build a roadmap on request

- Break the requested scope into steps with concrete deliverables and completion checks. Mark already completed work and use its outputs as inputs. Reuse the inventory from section 2 and rank candidates for each step using section 3. Pick one primary skill when the fit is verified. Add a supporting skill only when it makes a distinct contribution or the primary skill explicitly requires it. Reuse a skill across steps when it remains the best fit.
- Order steps by actual dependencies. Specify what output or user decision each dependent step needs. Show which independent steps can run in parallel, and distinguish dependencies from recommended order. If a skill needs access, an artifact, or another prerequisite, make the condition explicit. Prefer a verified usable fallback when it covers the same need. When no verified option fits, keep the step, identify the gap, and suggest a manual handoff where practical.
- Lead with the first actionable step. Use a compact table with the step and deliverable, dependencies, assigned skill and reason, and completion check. For large projects, detail the immediate milestone and summarize later milestones until the user asks for more. Keep the roadmap in the user's language and use exact skill names.
- When the user selects a step, give a handoff with the skill name, objective, required inputs, constraints, and expected output. Keep planning and handoff advisory. A roadmap request authorizes the plan only. If the user asks separately to execute a step, handle it as a new task with its own scope.
