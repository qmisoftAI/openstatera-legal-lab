// Legal Reasoning Lab: modified 2026-12-29; local derivative of RTR aia-rag 97a24ea9bac7. See FORK-CHANGES.md.
export interface LLMMessageParams {
  content: string;
  type:
    | "error"
    | "sources"
    | "evidence_incomplete"
    | "user"
    | "assistant"
    | "power_prompt"
    | "power_index"
    | "power_response"
    | "queue_position";
}

interface RelevantSource {
  id: string;
  title: string;
  content: string;
  num_tokens: number;
  skip: boolean;
  skip_reason: "" | "context_window" | "duplicate" | "missing_reference" | "parent_skipped";
}
export interface Source {
  id: string;
  dataset_id: string;
  dataset_sha256: string;
  score: number;
  content: string;
  title?: string;
  relevantChunks: RelevantSource[];
  num_tokens: number;
  skip: boolean;
  skip_reason: "" | "context_window" | "duplicate" | "missing_reference" | "parent_skipped";
}

export interface PowerUsageData {
  cpu_kWh: number;
  gpu_kWh: number;
  ram_kWh: number;
  total_kWh: number;
  duration: number;
}

export interface PowerDataDisplayed {
  cpu_kWh: number;
  gpu_kWh: number;
  ram_kWh: number;
  total_kWh: number;
  duration: number;
  label: string;
  name: string;
}

export type Step = "initial" | "research" | "prompt" | "output" | "done";
