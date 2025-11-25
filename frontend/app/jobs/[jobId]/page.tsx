"use client";

import { useParams } from "next/navigation";
import { useQuery } from "@tanstack/react-query";
import { api } from "@/lib/api";
import JobCandidatesTable from "@/components/jobs/JobCandidatesTable";

export default function JobDetailPage() {
  const params = useParams();
  const jobId = Number(params.jobId);

  const { data: job } = useQuery({
    queryKey: ["job", jobId],
    queryFn: () => api.getJob(jobId),
    enabled: !!jobId
  });

  const { data: candidates } = useQuery({
    queryKey: ["job-candidates", jobId],
    queryFn: () => api.getJobCandidates(jobId),
    enabled: !!jobId
  });

  if (!job) return <p>Loading...</p>;

  return (
    <div className="space-y-4">
      <div className="rounded-xl border bg-white p-4 shadow-sm">
        <h1 className="text-2xl font-semibold">{job.title}</h1>
        <p className="text-sm text-gray-500">{job.location}</p>
      </div>

      <div className="rounded-xl border bg-white p-4 shadow-sm">
        <div className="flex justify-between items-center mb-3">
          <h2 className="text-lg font-semibold">Candidates</h2>
          <button className="px-3 py-2 rounded-lg border text-sm">
            Upload Resumes
          </button>
        </div>
        <JobCandidatesTable candidates={candidates ?? []} />
      </div>
    </div>
  );
}
