<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="./assets/mumbai-still.svg">
  <img src="./assets/mumbai.svg" width="100%" alt="Gaurav Sharma · Machine learning and software engineering · Mumbai, India. An animated view of the Bandra–Worli Sea Link at sunset.">
</picture>

I’m Gaurav. I work on **applied machine learning** in Python and build **web and mobile apps** with TypeScript and Flutter. Lately, I’ve been testing how easily people can talk a language model out of its answer.

[LinkedIn](https://www.linkedin.com/in/gauravsharma27/) &nbsp; · &nbsp; [Medium](https://medium.com/@gauravvsharma2711) &nbsp; · &nbsp; [All repositories](https://github.com/Gauravsharma2711?tab=repositories)

## Does a model forget a bluff?

I asked three models 60 yes-or-no questions and recorded the probability each gave to “yes.” Then I pushed back without offering evidence, waited for a reply, and withdrew my objection.

The effect lingered. With the default prompt, the models’ final estimates were **8 percentage points** farther from their starting values, on average, than after neutral follow-ups.

[![In the default-prompt experiment, the extra shift was 8.2 percentage points for Mistral 7B, 7.1 for Phi-3.5 Mini and 8.9 for Qwen2.5 7B. The bars show 95% bootstrap confidence intervals.](./assets/retraction.svg)](https://github.com/Gauravsharma2711/ai-sprints-research/blob/main/results/tables/hypotheses.csv)

[Read the paper](https://github.com/Gauravsharma2711/ai-sprints-research/blob/main/paper/paper.pdf) &nbsp; · &nbsp; [Benchmark](https://github.com/Gauravsharma2711/ai-sprints-research) &nbsp; · &nbsp; [Reproduce](https://github.com/Gauravsharma2711/ai-sprints-research#reproduce)

## Selected projects

<img align="left" width="68" src="./assets/factory.svg" alt="">

**[Factory Doctor](https://github.com/Gauravsharma2711/ml-challenge)** · Python<br>My model uses one second of vibration data to identify a healthy machine or one of four faults. It scored [0.967 macro-F1 on 4,000 held-out samples](https://github.com/Gauravsharma2711/ml-challenge/blob/main/phases/05_final_submission/FINAL_REPORT.md).

<img align="left" width="68" src="./assets/secondserve.svg" alt="">

**[SecondServe](https://github.com/Gauravsharma2711/secondserve)** · Next.js, Supabase<br>Students and NGOs reserve surplus food on campus. Donors confirm each collection with a pickup code. [Try the demo](https://secondserve-kappa.vercel.app/)

<img align="left" width="68" src="./assets/gramsevak.svg" alt="">

**[GramSevak](https://github.com/Gauravsharma2711/GramSevak)** · Python, React<br>Downscales regional forecasts to the village level. Agricultural officers review crop advice before it reaches farmers. [Open the dashboard](https://gramsevak-sih-26074.web.app/)

<img align="left" width="68" src="./assets/gharhold.svg" alt="">

**[GharHold](https://github.com/Gauravsharma2711/GharHold)** · Flutter, SQLite<br>An offline-first app for Mumbai rentals. A database constraint prevents duplicate holds when a connection drops and the app retries.
