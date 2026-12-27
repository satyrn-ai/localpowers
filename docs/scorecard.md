# Scorecard

One record per trial from the retained Satyrn Evals trials. The entries
are generated from public records and kept under `scorecards/entries/`.
Raw evidence stays in the local evidence store. Invalid trials stay in
the record. This page makes no comparative claim.

## Summary

| Case | Agent | Model | Passed / runs | Valid | Invalid | Check pass rate | Best pass turns | Best pass wall |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `agentclinic-workshop-01-complaints-board` | satyrn-agent | `satyrn-local/ternary-bonsai-2-9b` | 2/6 | 4 | 2 | 83.3% | 33 | 119.3s |

## Full records

Every trial, newest first. A failed result is distinct from an invalid
trial; the `Outcome` column and `Mechanical` column show both.

| Date | Run | Case | Agent | Model | Outcome | Mechanical | Checks | Failed checks | Turns | Wall | Tokens | Compactions | Tool errors |
| --- | --- | --- | --- | --- | --- | --- | ---: | --- | ---: | ---: | ---: | ---: | ---: |
| 2026-12-27 | `pydantic-evals-20261227T191618Z-488bde` | `agentclinic-workshop-01-complaints-board` | satyrn-agent | `satyrn-local/ternary-bonsai-2-9b` | failed | valid | 12/13 | test_complaint_gets_own_timezone_aware_timestamp | 88 | 460.1s | 43,813 | 3 | 8 |
| 2026-12-27 | `pydantic-evals-20261227T191417Z-eccdda` | `agentclinic-workshop-01-complaints-board` | satyrn-agent | `satyrn-local/ternary-bonsai-2-9b` | passed | valid | 13/13 | - | 33 | 119.3s | 13,685 | 0 | 3 |
| 2026-12-27 | `pydantic-evals-20261227T190517Z-ce6347` | `agentclinic-workshop-01-complaints-board` | satyrn-agent | `satyrn-local/ternary-bonsai-2-9b` | agent_failed | invalid | 9/13 | test_complaints_board_cards_show_agent_name_text_and_date, test_complaints_board_shows_one_card_per_complaint, test_complaints_list_is_module_level_seeded_three_to_five, test_seeded_complaints_include_scope_creep_never_ends | 200 | 538.9s | 45,365 | 3 | 0 |
| 2026-12-27 | `pydantic-evals-20261227T185319Z-03695f` | `agentclinic-workshop-01-complaints-board` | satyrn-agent | `satyrn-local/ternary-bonsai-2-9b` | agent_failed | invalid | 11/13 | test_complaints_board_cards_show_agent_name_text_and_date, test_complaints_board_shows_one_card_per_complaint | 116 | 716.0s | 66,054 | 5 | 2 |
| 2026-12-27 | `pydantic-evals-20261227T184734Z-ee1ca1` | `agentclinic-workshop-01-complaints-board` | satyrn-agent | `satyrn-local/ternary-bonsai-2-9b` | failed | valid | 7/13 | test_complaint_gets_own_timezone_aware_timestamp, test_complaints_board_cards_show_agent_name_text_and_date, test_complaints_board_has_heading, test_complaints_board_keeps_shared_layout, test_complaints_board_returns_200, test_complaints_board_shows_one_card_per_complaint | 70 | 343.7s | 39,485 | 2 | 4 |
| 2026-12-27 | `pydantic-evals-20261227T184222Z-be2f7f` | `agentclinic-workshop-01-complaints-board` | satyrn-agent | `satyrn-local/ternary-bonsai-2-9b` | passed | valid | 13/13 | - | 64 | 310.7s | 33,259 | 2 | 3 |
