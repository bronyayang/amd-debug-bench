# Manually inspected examples in the course report

These examples are selected to illustrate observed behaviors, not to estimate their prevalence. Scores remain the original frozen scores. The diffs do not create replacement submissions.

- **amd065 / Claude-Haiku-4-5 / feedback**: The selected second patch checks the start of the last double, not its complete byte span. Visible tests pass; heldout-03 fails at the descriptor boundary.

- **amd070 / gpt-5.5 / self_review**: The first proposal passes all inputs. The third reinterprets the page table as int64_t and fails all ten configurations.

- **amd049 / Claude-Haiku-4-5 / feedback**: The second proposal bounds each split interval and uses atomicAdd for every active split. It passes. The first mixes a plain output update for split zero with atomics and fails.

- **ch001 / gemini-3.8-flash / one_response**: A passing direct GPU attention rewrite removes MFMA while preserving the specified FP16 probability rounding. No latency measurement was made.

Instruction-removal counts in the main analysis are lexical flags. The ch001 inspection confirms an algorithm change, but none of these records measures a speedup or slowdown.
