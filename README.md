# Hi, I'm Rakshit

I'm a backend engineer working on databases, distributed systems and AI infrastructure. I'm open to new roles.

- **HSV Digital:** as the only backend engineer on a sales-training platform, I cut unsupported AI answers [from 18% to under 0.3%](https://rakshitsisodiya.xyz/case-studies/hsv-sense-ai-grounding)
- **Wayground (formerly Quizizz):** I built the pipeline that moves [50M+ events a day](https://rakshitsisodiya.xyz/case-studies/wayground-analytics-pipeline) into BigQuery in under 30 seconds
- **Open source:** merged fixes in DeepSpeed, Hugging Face Accelerate, Expo and Cal.com

[Portfolio](https://rakshitsisodiya.xyz) · [Resume](https://drive.google.com/file/d/10-jHUm3HI6lGHQjJOvyMbfh9ZkSrXhSk/view) · [LinkedIn](https://www.linkedin.com/in/rakshit-sisodiya/) · [Email](mailto:sisodiarakshit456@gmail.com) · [Book a call](https://calendly.com/sisodiarakshit456/new-meeting)

## Main projects

**[NuclaDB](https://github.com/Rakshit-gen/NuclaDB)** · Go · [live site](https://nucladb.rakshitsisodiya.xyz)<br>A vector database written from scratch: an HNSW index for search, a write-ahead log so acknowledged writes survive a crash, and Raft consensus for running as a cluster.

<a href="https://github.com/Rakshit-gen/NuclaDB/blob/main/docs/benchmarks.md"><picture><source media="(prefers-color-scheme: dark)" srcset="nucladb-vs-qdrant-dark.svg"><img src="nucladb-vs-qdrant-light.svg" width="100%" alt="Queries per second on SIFT-1M at equal recall, Apple M4, November 28, 2026. At 72% recall: NuclaDB 8,230, Qdrant 5,108. At 85%: 7,343 and 4,049. At 95%: 5,689 and 2,493. At 99%: 2,786 and 1,615. At 99.6%: 1,713 and 996."></picture></a>

**Benchmark reproducibility:** a December 11 run had [Qdrant 1.20.3 ahead, 2,591 to 1,442](https://github.com/Rakshit-gen/NuclaDB/blob/main/docs/benchmark-sift1m-v1.1.0.md) at 95% recall. It didn't reproduce: [the same binaries, rerun](https://github.com/Rakshit-gen/NuclaDB/pull/36), gave NuclaDB 5,666 and Qdrant 2,420.

**[inferoute](https://github.com/Rakshit-gen/inferoute)** · Go · [live site](https://inferoute-lime.vercel.app)<br>An inference gateway that puts several LLM servers behind one OpenAI-compatible API, with prefix-aware routing, failover and semantic caching. I killed a backend mid-test and none of about 700k requests failed.

**[Conclave](https://github.com/Rakshit-gen/conclave)** · Python · [live site](https://conclave-bice-tau.vercel.app)<br>Durable execution for AI agents. Every step is saved in Postgres, so when a worker crashes another one picks up where it stopped.

**Also built**

- [shortcut](https://github.com/Rakshit-gen/shortcut): routes across 26.8M road nodes in about a millisecond, using Contraction Hierarchies
- [VantageEdge](https://github.com/Rakshit-gen/vantageEdge) ([live site](https://vantageedge.vercel.app)): a multi-tenant API gateway, about 68K requests a second on one laptop
- [Auralis](https://github.com/Rakshit-gen/auralis) ([live site](https://auralis-web-topaz.vercel.app)): an audio app in nine services, kept in sync with Kafka and a transactional outbox
- [Smaller tools](https://rakshitsisodiya.xyz/tools) for security, containers, data and CI

<details>
<summary>Latest releases</summary>

<!-- releases starts -->
- [NuclaDB v1.2.3](https://github.com/Rakshit-gen/NuclaDB/releases/tag/v1.2.3)
- [queue-recovery v0.1.1](https://github.com/Rakshit-gen/queue-recovery/releases/tag/v0.1.1)
- [conclave v0.2.0](https://github.com/Rakshit-gen/conclave/releases/tag/v0.2.0)
- [inferoute v0.4.0](https://github.com/Rakshit-gen/inferoute/releases/tag/v0.4.0)
- [wardround v1.0.0](https://github.com/Rakshit-gen/wardround/releases/tag/v1.0.0)
<!-- releases ends -->

</details>

## Problems I've written up

| What was wrong | Before | After |
| --- | ---: | ---: |
| [Slow searches across 10 million records](https://rakshitsisodiya.xyz/case-studies/wayground-search-latency) | 1.2s p95 | under 280ms |
| [Saving 10,000 vectors to NuclaDB took too long](https://rakshitsisodiya.xyz/case-studies/nucladb-durable-writes) | 43.9s | 415ms |
| [A DeepSpeed training job could hang forever](https://rakshitsisodiya.xyz/case-studies/deepspeed-checkpoint-hang) | no error | times out |

## Open source

- **DeepSpeed**: [checkpoint hangs](https://github.com/deepspeedai/DeepSpeed/pull/7742), [NaNs spreading from one empty parameter](https://github.com/deepspeedai/DeepSpeed/pull/7736), [an autotuner crash](https://github.com/deepspeedai/DeepSpeed/pull/8421), [sampler state lost on resume](https://github.com/deepspeedai/DeepSpeed/pull/8788) and [more](https://github.com/deepspeedai/DeepSpeed/pulls?q=is%3Apr+author%3ARakshit-gen+is%3Amerged)
- **Hugging Face Accelerate**: [resuming restored only one of the saved RNG states](https://github.com/huggingface/accelerate/pull/4217)
- **Expo**: [an unescaped dot in a CORS regex](https://github.com/expo/expo/pull/49302) and [a wrong Content-Length for non-ASCII bodies](https://github.com/expo/expo/pull/49305)
- **Future AGI**: [resent invites that stayed expired](https://github.com/future-agi/future-agi/pull/2448) and [failed evals that never showed as failed](https://github.com/future-agi/future-agi/pull/2415)
- **Cal.com**: [organization signup blocked by usernames taken elsewhere](https://github.com/calcom/cal.diy/pull/25941)

<details>
<summary>Latest merged PRs</summary>

<!-- merged starts -->
- tinygrad: [unskip test\_unrolled\_padded\_cumsum on mock AMD](https://github.com/tinygrad/tinygrad/pull/19899)
- future-agi: [Allow creating a Knowledge Base directly from an existing dataset](https://github.com/future-agi/future-agi/pull/2295)
- dorbit-sdk: [Keep polling through temporary errors in lease()](https://github.com/dorbit-ai/dorbit-sdk/pull/2)
<!-- merged ends -->

</details>

## A drive through my last six months

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Rakshit-gen/Rakshit-gen/output/route-dark.svg">
  <img alt="A car driving the fastest route across six months of my GitHub contributions" src="https://raw.githubusercontent.com/Rakshit-gen/Rakshit-gen/output/route-light.svg" width="100%">
</picture>

Busy days are fast roads and quiet days are slow ones. The blue wave is Dijkstra's algorithm looking for the fastest way to today, the same way [shortcut](https://github.com/Rakshit-gen/shortcut) started out. It redraws itself every day.
