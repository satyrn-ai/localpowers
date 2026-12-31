# Model policy

[ADR 0001](../../../../docs/adr/0001-use-open-weight-models.md) limits which models may do
development, evaluation and review work here. Pax is the development agent; DeepSeek Flash
`deepseek:deepseek-flash` implements and Kimi K3.1 reviews.

## Name the weights, not the route

A route label is not a model name. A reviewer must be able to check what you used against a
licence. Record:

- **Weights**: family, checkpoint and quant — for example `Qwen3.8-Flash-Next GSQ-RCO,
  IQ3_XXS`.
- **Provider or host class**: self-hosted endpoint, laptop runtime, or a named cloud service.
- **Route label**, separately: the alias your harness shows you, such as `tina4-gateway`.

```
Model: Qwen3.8-Flash-Next GSQ-RCO via <self-hosted endpoint> (route: tina4-gateway)
Harness: Pax
```

Trailers are a convention, not a gate here. Copy the form your project record already uses;
do not invent a new one.

## When a route is a label instead of an answer

A gateway reports a model id that names a router alias, not the weights behind it. Follow the
chain: the served id, then the router configuration, then the model file or runtime it loads.
Read what the endpoint actually serves before you name it.

```bash
curl -s <base-url>/models | jq '.data[].id'   # a route label, not an answer
```

The served id is only the first hop. A router alias, a quant name and an advertised context
window can all be wrong: one gateway advertised a window far larger than its backend serves.
A model that answers with the identity you asked for is confirming your guess, not naming
itself — ask it to quote a distinctive phrase from its own system prompt and check whether
the reply reproduces or denies it. Confirm weights from the artifact or runtime configuration
you can read, never from the model.

If you cannot reach the weights, write "Unknown" and say what you checked. An honest unknown
is admissible; a guessed checkpoint is not. If you ran no model, say that too: `Model: none`.

## The subject model of a trial

The experiments here measure a small model. Its record carries the weights, provider, worker
revision and configuration as part of the claim, because the claim is about that model. A
different quant, backend or host is a different identity: give it its own block rather than
pooling hosts.
