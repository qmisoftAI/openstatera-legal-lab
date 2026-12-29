# Concept review against RTR source code

Reviewed 29 December 2026 against upstream commit
`97a24ea9bac7ae4492c921280dad85fca6da634a` and the current Legal Reasoning Lab
sources. Findings concern inspected execution paths, not a complete security
audit. No RTR services, model inference, network retrieval or legal benchmark
were executed. All 185 upstream snapshot files still match the baseline.

## Decision

Keep Legal Reasoning Lab as the application and evidence authority. Borrow
RTR's curated chunk/reference model and transparent retrieval interface,
behind a local retrieval boundary. Keep qwen3.5:9b and our existing source,
scope, privacy and citation gates. A full application replacement would lose
important controls without demonstrating better legal outcomes.

The principal missing capability is evidence discovery and assembly between
the archived sources and the model. More synchronized documents alone will
not solve this gap. Model agreement and exact quotations do not prove that
all necessary exceptions or authorities were considered.

## Observed RTR pipeline

`main.py` checks model availability and constructs dataset indexes. A chat
request selects a dataset, embeds the question, ranks chunks by cosine
similarity, expands directly annotated related chunks, packs context and
streams a prompted model response. The interface displays sources and
skipped passages. The annotation tool edits chunks and reference links.

| Area | Inspected code and finding | Consequence for our design |
| --- | --- | --- |
| Curated legal chunks | `models/manual_index.py`, `services/index_service.py`: titles, contents, keywords and explicit related IDs. | Adopt legal-unit boundaries and version-bound links; retain exact source offsets and hashes. |
| Retrieval | `IndexService.get_top_chunks`: cosine top-N; keywords and negative keywords are stored but are not used in the inspected ranking path. | Implement exact provision/keyword lookup plus semantic search; do not describe the current RTR path as hybrid retrieval. |
| Reference expansion | Direct related IDs are expanded one level; `_create_index` filters IDs not in the included chunk set. | Record unresolved links and bounded multi-step expansion, cycle protection, and why each passage was selected. Do not silently erase missing dependencies. |
| Context selection | `query_index`: first oversized candidate sets a global context-window flag and skips subsequent candidates. | Avoid unnecessary starvation of later short passages; reserve space for material dependencies and report omissions. Selection remains incomplete if a necessary dependency cannot fit. |
| Token budget | `tokenizer_service.py`: cl100k_base; budget is context minus a fixed buffer. The query token count is logged but not subtracted explicitly; full formatted prompt/output overhead is not measured there. | Budget the actual Qwen prompt, query, metadata and output reserve. Character counts or another tokenizer can only be conservative estimates, never exact Qwen counts. |
| Prompt and citations | `prompt_utils.py`, `chat_service.py`: dataset instructions/context/question become one user message; the answer is streamed without a programmatic citation check in this path. | Preserve structured claims, exact source checks and applicability gates; treat source text as untrusted input. Instruction wording is not an enforcement mechanism. |
| Source identity | `models/sources.py`: top-level returned Source has no stable chunk ID, original-source hash, legal version or applicability fields. | Return stable passage/snapshot IDs and complete provenance, then validate citations against precisely the evidence supplied. |
| Index reuse | Source-file hash and embedding-model name trigger rebuilding. | Also pin embedding digest, chunker/config/schema versions; a model tag can change while retaining its name. Write indexes atomically and fail visibly on corruption. |
| Privacy | `chat_service.py` logs prompts/responses and can send prompts, sources and answers to configured Matomo. | Keep private reasoning local, disable optional telemetry for our installation, avoid narrative logging by default, and separate private run artifacts from public-law Git. |
| Concurrency | `api/router.py`: request counter reports positions; no serialization queue is enforced by that counter. | Keep coordinated model scheduling; counters are not memory admission control. |
| Deployment | Ollama adapter exists; startup may pull missing configured models; current Compose defaults to a separate vLLM address. | Preflight the exact installed Qwen model and endpoint; no unintended pull, replacement or cloud fallback. |
| Power reporting | `power_meter_service.py` samples NVIDIA device index 0 and estimates other consumption. | Do not use its energy numbers as full two-GPU utilization or capacity evidence. Observe each GPU separately. |

Dataset prompts also prefer RTR explanatory material. For our broader system,
statutes, judgments, recitals and guidance require separate authority labels;
retrieval priority must not imply a universal legal hierarchy. Uncertain
interpretations and conflicts must remain explicit.

## Dataset inspection

The read-only standard-library inspection is saved in
`dataset-inspection-97a24ea9bac7.json`, including dataset SHA-256 values and
examples of unresolved links. It inspected nonempty titled chunk dictionaries;
it did not execute upstream Pydantic validation or establish legal currency.

| Dataset | Included chunk shapes | Reference edges | Missing target edges |
| --- | ---: | ---: | ---: |
| German AI Act | 547 | 1,718 | 2 |
| English AI Act | 532 | 1,536 | 13 |
| German Data Act | 295 | 930 | 0 |

No duplicate IDs were found within those sets. Missing-edge counts are not
counts of repealed provisions or proof of a wrong answer. Existing links are
not independently validated legal dependencies. Treat the shipped annotations
as candidate research aids, not automatically approved legal evidence.

## Revised application concept

1. **Acquire and preserve.** Bounded official online requests extend immutable
   local originals and extracts, with provider/version/language identities,
   timestamps, technical reports and local public-source Git history.
2. **Discover locally.** Search across available local material, including
   clearly marked pending candidates for inspection. Filter explicitly by
   system, language, instrument and version/date intent. Do not silently pick
   the latest capture or treat it as law applicable on a historical case date.
3. **Assemble evidence.** Build passages from pinned snapshots; expand observed
   and curated references with different labels. Attach original offsets,
   selection reasons, review states and missing dependencies. Separate binding
   sources from explanatory material. A missing reference creates a follow-up
   request, not an inference of repeal.
4. **Review and reason.** Discovery is useful before review, but only eligible,
   explicitly scope-assigned evidence enters supported substantive reasoning.
   Pending evidence stays inspectable. Applicability, unresolved material
   dependencies and insufficient facts remain explicit blockers or questions.
5. **Validate and report.** Check structured claim citations and exact passages
   against the actual packet. Report supported findings, conflicting evidence,
   uncertainty and unanswered issues separately. Passing structural checks is
   not independent validation of interpretation or exhaustive legal coverage.
6. **Evaluate corrections.** Reviewed cases establish required evidence and
   acceptable conclusions. Store corrections as reviewed evaluation/annotation
   records; no automatic retraining, source approval or generalization from a
   single case. Re-run affected evaluations after source/index/prompt changes.

Legal effective dates, application dates and transitional provisions need
separate treatment; a single source effective interval cannot express every
case. Cross-border roles and case-law authority remain separate research
problems, not properties that vector similarity can establish.

## Implementation sequence and acceptance checks

**First deliverable: offline evidence search in the existing UI.** Exact ID
and keyword lookup over registered legal snapshots, explicit filters,
verifiable snippets and an inspect-source link. Display pending/historical
states. No private-document indexing, automatic source attachment or GPU
dependency. Manual checks must show exact text-offset/hash resolution,
wrong-version exclusion when filtered, visible empty results, and unchanged
review status. This deliverable remains unimplemented at this review.

**Second: version-bound reference assembly.** A link table records originating
snapshot, target locator/version, relation type, discovery method and review
state. Show unresolved targets. Inspect a definition/exception/transitional
example, a cycle, a missing target and a changed version. Source updates
invalidate affected derived indexes/links without deleting historical records.

**Third: semantic retrieval using available GPU capacity.** Add a separately
pinned embedding model only after measuring misses of the keyword baseline.
Measure per-GPU memory with Qwen loaded and representative context. Assign
embedding workloads explicitly or serialize them; 16 GB plus 8 GB is not one
automatic allocation. Cache embeddings by source/chunk/model digest. Do not
add reranking until its measured gain justifies memory and latency.

**Fourth: packet-based Qwen evaluation.** Use independently reviewed required
sources and answers, with held-out variants: definitions, exclusions, dates,
conflicting guidance, unavailable sources and insufficient facts. Measure
required-source recall, wrong-version inclusion, unresolved dependencies,
invalid citations, unsupported conclusions, correct/incorrect abstention,
latency and memory. No numerical reliability claim is justified yet. Current
CRA/NNN studies remain drafts, and AI Act evaluation examples need review.

## Version and storage policy

The original clone stays upstream-only. This integration repository retains
the pinned working snapshot, baseline and adaptation/review commits with no
remote. `.legal_history` remains public legal content only. Derived indexes,
private run packets, model files and runtime logs belong in separate local
runtime stores. Dataset imports must first be reconciled with official
archived versions; copying RTR JSON does not make it approved or current.

An RTR sandbox is optional for comparisons, not a prerequisite for the first
deliverable. No full second UI, privileged metric stack or Mistral installation
is needed to make progress on offline evidence search.
