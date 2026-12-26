# Rakshit Sisodiya

I build backends, databases and the infrastructure under AI products. Most recently I was the only backend engineer on a sales-training platform at HSV Digital, and before that I worked on search and analytics at Wayground (formerly Quizizz). I also wrote [NuclaDB](https://github.com/Rakshit-gen/NuclaDB), a vector database in Go, and I fix bugs in projects like DeepSpeed and Expo.

I'm open to new roles. [Portfolio](https://rakshitsisodiya.xyz) · [LinkedIn](https://www.linkedin.com/in/rakshit-sisodiya/) · [Email](mailto:sisodiarakshit456@gmail.com) · [Book a call](https://calendly.com/sisodiarakshit456/new-meeting)

<table>
<tr>
<td valign="top" width="40%">

### Latest releases

<!-- releases starts -->
- [NuclaDB v1.2.3](https://github.com/Rakshit-gen/NuclaDB/releases/tag/v1.2.3)
- [queue-recovery v0.1.1](https://github.com/Rakshit-gen/queue-recovery/releases/tag/v0.1.1)
- [conclave v0.2.0](https://github.com/Rakshit-gen/conclave/releases/tag/v0.2.0)
- [inferoute v0.4.0](https://github.com/Rakshit-gen/inferoute/releases/tag/v0.4.0)
- [wardround v1.0.0](https://github.com/Rakshit-gen/wardround/releases/tag/v1.0.0)
<!-- releases ends -->

</td>
<td valign="top" width="60%">

### Merged in other people's projects

<!-- merged starts -->
- tinygrad: [unskip test\_unrolled\_padded\_cumsum on mock AMD](https://github.com/tinygrad/tinygrad/pull/19899)
- future-agi: [Allow creating a Knowledge Base directly from an existing dataset](https://github.com/future-agi/future-agi/pull/2295)
- dorbit-sdk: [Keep polling through temporary errors in lease()](https://github.com/dorbit-ai/dorbit-sdk/pull/2)
- dorbit-sdk: [Release the lease after any failed acquire in lease()](https://github.com/dorbit-ai/dorbit-sdk/pull/1)
- DeepSpeed: [Restore the data sampler's own RNG when resuming from a checkpoint](https://github.com/deepspeedai/DeepSpeed/pull/8788)
<!-- merged ends -->

</td>
</tr>
</table>

## Things I've built

**[NuclaDB](https://github.com/Rakshit-gen/NuclaDB)** · [site](https://nucladb.rakshitsisodiya.xyz)<br>
A vector database with its own HNSW index, write-ahead log, snapshots and Raft cluster mode. I check it against a running Qdrant server:

<a href="https://github.com/Rakshit-gen/NuclaDB/blob/main/docs/benchmarks.md"><picture><source media="(prefers-color-scheme: dark)" srcset="nucladb-vs-qdrant-dark.svg"><img src="nucladb-vs-qdrant-light.svg" width="100%" alt="Queries per second on SIFT-1M at equal recall. At 72% recall: NuclaDB 8,230, Qdrant 5,108. At 85%: 7,343 and 4,049. At 95%: 5,689 and 2,493. At 99%: 2,786 and 1,615. At 99.6%: 1,713 and 996."></picture></a>

**[inferoute](https://github.com/Rakshit-gen/inferoute)** · [site](https://inferoute-lime.vercel.app)<br>
Makes several LLM servers look like one OpenAI endpoint. It sends each conversation back to the backend that already has it cached. With one of two backends killed mid-run, none of about 700k requests failed. Go.

**[Conclave](https://github.com/Rakshit-gen/conclave)** · [site](https://conclave-bice-tau.vercel.app)<br>
Runs durable workflows for AI agents with nothing but Postgres. If a worker crashes, another one continues from the last saved step. Python.

**[shortcut](https://github.com/Rakshit-gen/shortcut)**<br>
Finds driving routes across South India's 26.8 million road nodes in 0.98ms at the median. Plain Dijkstra takes 2.56s on the same map. Go.

**[VantageEdge](https://github.com/Rakshit-gen/vantageEdge)** · [site](https://vantageedge.vercel.app)<br>
A multi-tenant API gateway that never reads its database while serving a request. About 68K requests a second on one laptop. Go.

**[Auralis](https://github.com/Rakshit-gen/auralis)** · [site](https://auralis-web-topaz.vercel.app)<br>
An audio series app split into nine services, mostly to work through what that split breaks. Go, Python and Java.

Smaller tools: [queue-recovery](https://github.com/Rakshit-gen/queue-recovery) ([site](https://rakshit-gen.github.io/queue-recovery/)) kills queue workers and checks no job is lost, [presign](https://github.com/Rakshit-gen/presign) flags wallet drainers before you sign, [layerlens](https://github.com/Rakshit-gen/layerlens) shows what each container layer hides, [rowdiff](https://github.com/Rakshit-gen/rowdiff) diffs CSVs bigger than RAM, and [depblast](https://github.com/Rakshit-gen/depblast) finds which of your projects ship a bad package. [All of them](https://rakshitsisodiya.xyz/tools).

## Problems I've written up

| What was wrong | Before | After |
| --- | ---: | ---: |
| [An AI assistant made things up, with citations](https://rakshitsisodiya.xyz/case-studies/hsv-sense-ai-grounding) | 18% of answers | under 0.3% |
| [Slow searches across 10 million records](https://rakshitsisodiya.xyz/case-studies/wayground-search-latency) | 1.2s p95 | under 280ms |
| [NuclaDB called fsync once per vector](https://rakshitsisodiya.xyz/case-studies/nucladb-durable-writes) | 43.9s for 10,000 | 415ms |
| [DeepSpeed waited forever on a dead checkpoint process](https://rakshitsisodiya.xyz/case-studies/deepspeed-checkpoint-hang) | hung, no error | times out instead |

## Upstream fixes

- **DeepSpeed**: [checkpoint hangs](https://github.com/deepspeedai/DeepSpeed/pull/7742), [NaNs spreading from one empty parameter](https://github.com/deepspeedai/DeepSpeed/pull/7736), [an autotuner crash](https://github.com/deepspeedai/DeepSpeed/pull/8421), [sampler state lost on resume](https://github.com/deepspeedai/DeepSpeed/pull/8788) and [more](https://github.com/deepspeedai/DeepSpeed/pulls?q=is%3Apr+author%3ARakshit-gen+is%3Amerged)
- **Hugging Face Accelerate**: [resuming restored only one of the saved RNG states](https://github.com/huggingface/accelerate/pull/4217)
- **Expo**: [an unescaped dot in a CORS regex](https://github.com/expo/expo/pull/49302) and [a wrong Content-Length for non-ASCII bodies](https://github.com/expo/expo/pull/49305)
- **Future AGI**: [resent invites that stayed expired](https://github.com/future-agi/future-agi/pull/2448) and [failed evals that never showed as failed](https://github.com/future-agi/future-agi/pull/2415)
- **Cal.com**: [organization signup blocked by usernames taken elsewhere](https://github.com/calcom/cal.diy/pull/25941)

[Still open](https://github.com/pulls?q=is%3Apr+author%3ARakshit-gen+is%3Aopen): Temporal, Ollama, Supabase, Prometheus and CockroachDB.

## What I use

Go and Python for most backends, Rust when memory matters, TypeScript with NestJS or Next.js for products. PostgreSQL, Redis, Kafka and OpenSearch for data. Docker, Terraform and OpenTelemetry on AWS or GCP.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Rakshit-gen/Rakshit-gen/output/snake-dark.svg">
  <img alt="A snake eating my contribution graph" src="https://raw.githubusercontent.com/Rakshit-gen/Rakshit-gen/output/snake.svg" width="100%">
</picture>
