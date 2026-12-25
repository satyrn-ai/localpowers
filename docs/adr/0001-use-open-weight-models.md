# 2026-12-25 - Use open-weight models

## Decision

Development, eval inference, implementation, and review must use open-weight
models whose licenses permit those uses. Do not use frontier-lab models from
OpenAI, Anthropic, or Google Gemini.

## Context and rationale

Localpowers studies how small local models fail and how deterministic
workflows answer those failures. Restrictions on output use or competing-model
training conflict with this work. Localpowers adopts the accepted policy from
Satyrn Evals and Satyrn Agent.

Related records: [development process](../sdd.md), kickoff brief (`KICKOFF.md`),
and setup assumptions (`PATHS.md`).

### Options considered

- Frontier-lab models from OpenAI, Anthropic, or Google Gemini: rejected
  because output-use and competing-model terms conflict with Satyrn work.
- Open weights without a terms review: rejected because open weights alone do
  not prove that current license and service terms permit every intended use.

## Impact and next steps

- Use self-hosted or hosted inference only when the model is open-weight. Its
  current license and service terms must permit eval, harness, and fine-tuning
  uses. Record that review with the model choice.
- Do not use OpenAI, Anthropic, or Gemini models in eval configuration,
  development agents, or review agents.
- Review the current license and service terms before every model or provider
  change. Specific providers, such as DeepSeek or Kimi, are operational choices
  and can change without a new ADR when the replacement obeys this policy.
- Replace this policy through a new ADR that supersedes this one.
