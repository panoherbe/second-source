# Protocol, draft 0 (29 December 2026)

Question: do checks with an outside source find more wrong results in AI-written research code than more tests do?
Nothing has been measured yet. The final version gets a date and a DOI before the first run.

1. **Tasks.** Up to 150 research coding tasks, drawn at random with a published seed from three open collections:
   [SciCode](https://arxiv.org/abs/2407.13168) (80 problems), [ScienceAgentBench](https://arxiv.org/abs/2410.05080)
   (the 38 of 102 tasks that end in data, not in a picture; counted on 29 December 2026 from the output file names in the
   [verified version](https://huggingface.co/datasets/osunlp/ScienceAgentBench)) and [BixBench](https://arxiv.org/abs/2503.00096) (one numerical
   question from each of about 50 analyses). None is used to develop the tool. Task numbers are published, not the benchmark files.
   Before the draw, a count on separate development tasks shows how often an outside source exists. If one exists for fewer than half of them,
   analyses of public data are added; the published value that sets the label is blocked for all arms.
2. **Frozen programs.** An AI agent solves each task once. From these programs, 30 that run cleanly but give a wrong
   result and 30 that give the right one are drawn. If there are fewer, the largest equal number is used. All arms check the
   same programs with the same tool version.
3. **Right or wrong.** The benchmark's own criterion: a reference value with a tolerance, or a published threshold; where a
   benchmark gives no tolerance, this protocol fixes one. Two human reviewers confirm each label. Disagreements are published and counted separately.
4. **Outside source.** A source is outside if a person can open it without the program and without the task text.
5. **Arms.** A: the agent that wrote the code. B: a fresh agent that sees the code. C: a fresh agent that does not see the
   code. D: like C, but every check must name an outside source.
6. **Equal budget.** Same model, same limit on tokens and tool calls, at most five checks per program, three runs per arm.
   A finding counts if it appears in at least two of the three runs.
7. **No leaks.** All arms may use the web. The paper behind a task, its code and the benchmark files are blocked for all
   arms. The logs are searched for them.
8. **Blind review.** Every finding is rewritten in one neutral form that does not show the arm. Reviewers judge at most one
   finding per arm and program. A finding counts if it shows that the result is wrong and gives a correct
   reason; it does not have to name the faulty line.
9. **Measured.** Wrong results found for the right reason, false alarms on right results, how often no outside source was
   found, minutes of human time per program.
10. **Success, fixed in advance.** D finds at least 9 more of the 30 wrong results than A, with at most 3 false alarms on the
    30 right ones. If there are fewer than 30 programs per group, the same shares apply: D finds at least 30 percentage points
    more of the wrong results than A, with false alarms on at most 10% of the right ones. Second fixed comparison: D against C,
    which shows what the outside source adds. Anything else is reported just as openly.
