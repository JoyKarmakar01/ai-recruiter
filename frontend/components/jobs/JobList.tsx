"use client";

import Link from "next/link";
import type { Job } from "@/lib/types";

export default function JobList({ jobs }: { jobs: Job[] }) {
  if (!jobs.length) return <p>No jobs yet.</p>;

  return (
    <div className="rounded-xl border bg-white shadow-sm overflow-hidden">
      <table className="w-full text-sm">
        <thead className="bg-gray-50 border-b">
          <tr>
            <th className="text-left px-4 py-2">Title</th>
            <th className="text-left px-4 py-2">Location</th>
            <th className="text-left px-4 py-2">Status</th>
            <th className="text-left px-4 py-2">Created</th>
          </tr>
        </thead>
        <tbody>
          {jobs.map((job) => (
            <tr key={job.id} className="border-t hover:bg-gray-50">
              <td className="px-4 py-2">
                <Link href={`/jobs/${job.id}`} className="text-blue-600">
                  {job.title}
                </Link>
              </td>
              <td className="px-4 py-2">{job.location ?? "-"}</td>
              <td className="px-4 py-2">{job.status}</td>
              <td className="px-4 py-2">
                {new Date(job.created_at).toLocaleDateString()}
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
