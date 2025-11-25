import type { Job, CandidateWithScore } from "./types";

const BASE_URL =
  process.env.NEXT_PUBLIC_API_URL ?? "http://localhost:8000/api/v1";

async function request<T>(path: string, options?: RequestInit): Promise<T> {
  const res = await fetch(`${BASE_URL}${path}`, {
    ...options,
    headers: {
      "Content-Type": "application/json",
      ...(options?.headers || {})
    }
    // TODO: attach auth token from cookie/local storage
  });
  if (!res.ok) {
    throw new Error(`API error: ${res.status}`);
  }
  return res.json();
}

export const api = {
  getJobs(): Promise<Job[]> {
    return request<Job[]>("/jobs");
  },
  getJob(id: number): Promise<Job> {
    return request<Job>(`/jobs/${id}`);
  },
  getJobCandidates(jobId: number): Promise<CandidateWithScore[]> {
    return request<CandidateWithScore[]>(`/matches/job/${jobId}`);
  }
};
