"use client";

import { useQuery } from "@tanstack/react-query";
import { api } from "@/lib/api";
import JobList from "@/components/jobs/JobList";

export default function JobsPage() {
  const { data, isLoading } = useQuery({
    queryKey: ["jobs"],
    queryFn: () => api.getJobs()
  });

  return (
    <div>
      <div className="flex justify-between items-center mb-4">
        <h1 className="text-2xl font-semibold">Jobs</h1>
        <button className="px-3 py-2 rounded-lg bg-black text-white text-sm">
          New Job
        </button>
      </div>
      {isLoading ? <p>Loading...</p> : <JobList jobs={data ?? []} />}
    </div>
  );
}
