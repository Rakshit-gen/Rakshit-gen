# Hi, I'm Rakshit

I'm a backend engineer. I build databases, gateways and the systems that AI products run on, and I'm open to new roles.

- **Before:** the only backend engineer on a sales-training platform at HSV Digital, and search and analytics at Wayground (formerly Quizizz)
- **On the side:** [NuclaDB](https://github.com/Rakshit-gen/NuclaDB), a vector database I wrote in Go
- **Open source:** merged fixes in DeepSpeed, Hugging Face Accelerate, Expo and Cal.com

[Portfolio](https://rakshitsisodiya.xyz) · [LinkedIn](https://www.linkedin.com/in/rakshit-sisodiya/) · [Email](mailto:sisodiarakshit456@gmail.com) · [Book a call](https://calendly.com/sisodiarakshit456/new-meeting)

New here? Start with [why an AI assistant made things up 18% of the time](https://rakshitsisodiya.xyz/case-studies/hsv-sense-ai-grounding), and how I got that under 0.3%.

## Main projects

**[NuclaDB](https://github.com/Rakshit-gen/NuclaDB)** · Go · [live site](https://nucladb.rakshitsisodiya.xyz)<br>A database that finds similar text or images by their embeddings. I wrote the search index, the crash-safe storage and the clustering, and I test it against Qdrant:

<a href="https://github.com/Rakshit-gen/NuclaDB/blob/main/docs/benchmarks.md"><picture><source media="(prefers-color-scheme: dark)" srcset="nucladb-vs-qdrant-dark.svg"><img src="nucladb-vs-qdrant-light.svg" width="100%" alt="Queries per second on SIFT-1M at equal recall. At 72% recall: NuclaDB 8,230, Qdrant 5,108. At 85%: 7,343 and 4,049. At 95%: 5,689 and 2,493. At 99%: 2,786 and 1,615. At 99.6%: 1,713 and 996."></picture></a>

**[inferoute](https://github.com/Rakshit-gen/inferoute)** · Go · [live site](https://inferoute-lime.vercel.app)<br>Puts several LLM servers behind one OpenAI-style address. When a server dies, requests move to another: I killed one mid-test and none of about 700k requests failed.

**[Conclave](https://github.com/Rakshit-gen/conclave)** · Python · [live site](https://conclave-bice-tau.vercel.app)<br>Lets AI agent workflows survive crashes. Every step is saved in Postgres, so another worker picks up where the last one stopped.

**[shortcut](https://github.com/Rakshit-gen/shortcut)** · Go<br>Finds driving routes across South India, a map of 26.8 million points, in about a millisecond. The textbook algorithm takes 2.56 seconds.

**[VantageEdge](https://github.com/Rakshit-gen/vantageEdge)** · Go · [live site](https://vantageedge.vercel.app)<br>One front door for many customers' APIs, with login, rate limits and caching. Handles about 68K requests a second on one laptop.

**[Auralis](https://github.com/Rakshit-gen/auralis)** · Go, Python, Java · [live site](https://auralis-web-topaz.vercel.app)<br>An audio series app split into nine services. I built it to learn how to keep separate services in sync when one of them fails.

**Smaller tools**

- [presign](https://github.com/Rakshit-gen/presign) warns you before you sign a crypto transaction that would drain your wallet
- [layerlens](https://github.com/Rakshit-gen/layerlens) shows what is taking up space in a container image
- [rowdiff](https://github.com/Rakshit-gen/rowdiff) compares two CSV files, even ones bigger than your RAM
- [depblast](https://github.com/Rakshit-gen/depblast) finds which of your projects use a bad package version

There are more on [my site](https://rakshitsisodiya.xyz/tools).

## Latest releases

<!-- releases starts -->
- [NuclaDB v1.2.3](https://github.com/Rakshit-gen/NuclaDB/releases/tag/v1.2.3)
- [queue-recovery v0.1.1](https://github.com/Rakshit-gen/queue-recovery/releases/tag/v0.1.1)
- [conclave v0.2.0](https://github.com/Rakshit-gen/conclave/releases/tag/v0.2.0)
- [inferoute v0.4.0](https://github.com/Rakshit-gen/inferoute/releases/tag/v0.4.0)
- [wardround v1.0.0](https://github.com/Rakshit-gen/wardround/releases/tag/v1.0.0)
<!-- releases ends -->

## Problems I've written up

| What was wrong | Before | After |
| --- | ---: | ---: |
| [An AI assistant made things up, with citations](https://rakshitsisodiya.xyz/case-studies/hsv-sense-ai-grounding) | 18% of answers | under 0.3% |
| [Slow searches across 10 million records](https://rakshitsisodiya.xyz/case-studies/wayground-search-latency) | 1.2s | under 280ms |
| [Saving 10,000 vectors to NuclaDB took too long](https://rakshitsisodiya.xyz/case-studies/nucladb-durable-writes) | 43.9s | 415ms |
| [A DeepSpeed training job could hang forever](https://rakshitsisodiya.xyz/case-studies/deepspeed-checkpoint-hang) | no error | times out |

Search times are p95: 95% of searches were faster than this.

## Open source

- **DeepSpeed**: [checkpoint hangs](https://github.com/deepspeedai/DeepSpeed/pull/7742), [NaNs spreading from one empty parameter](https://github.com/deepspeedai/DeepSpeed/pull/7736), [an autotuner crash](https://github.com/deepspeedai/DeepSpeed/pull/8421), [sampler state lost on resume](https://github.com/deepspeedai/DeepSpeed/pull/8788) and [more](https://github.com/deepspeedai/DeepSpeed/pulls?q=is%3Apr+author%3ARakshit-gen+is%3Amerged)
- **Hugging Face Accelerate**: [resuming restored only one of the saved RNG states](https://github.com/huggingface/accelerate/pull/4217)
- **Expo**: [an unescaped dot in a CORS regex](https://github.com/expo/expo/pull/49302) and [a wrong Content-Length for non-ASCII bodies](https://github.com/expo/expo/pull/49305)
- **Future AGI**: [resent invites that stayed expired](https://github.com/future-agi/future-agi/pull/2448) and [failed evals that never showed as failed](https://github.com/future-agi/future-agi/pull/2415)
- **Cal.com**: [organization signup blocked by usernames taken elsewhere](https://github.com/calcom/cal.diy/pull/25941)

**Latest merged**

<!-- merged starts -->
- tinygrad: [unskip test\_unrolled\_padded\_cumsum on mock AMD](https://github.com/tinygrad/tinygrad/pull/19899)
- future-agi: [Allow creating a Knowledge Base directly from an existing dataset](https://github.com/future-agi/future-agi/pull/2295)
- dorbit-sdk: [Keep polling through temporary errors in lease()](https://github.com/dorbit-ai/dorbit-sdk/pull/2)
<!-- merged ends -->

I also have [open PRs](https://github.com/pulls?q=is%3Apr+author%3ARakshit-gen+is%3Aopen) in Temporal, Ollama, Supabase, Prometheus and CockroachDB.

## What I use

- **Languages:** Go, Python, TypeScript, Rust
- **Data:** PostgreSQL, Redis, Kafka, OpenSearch
- **Running it:** Docker, Terraform and OpenTelemetry, on AWS or GCP

## A drive through my last six months

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Rakshit-gen/Rakshit-gen/output/route-dark.svg">
  <img alt="A car driving the fastest route across six months of my GitHub contributions" src="https://raw.githubusercontent.com/Rakshit-gen/Rakshit-gen/output/route-light.svg" width="100%">
</picture>

Busy days are fast roads and quiet days are slow ones. The blue wave is Dijkstra's algorithm looking for the fastest way to today, the same way [shortcut](https://github.com/Rakshit-gen/shortcut) started out. It redraws itself every day.
