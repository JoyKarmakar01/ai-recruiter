"use client";

import type { CandidateWithScore } from "@/lib/types";

export default function JobCandidatesTable({
  candidates
}: {
  candidates: CandidateWithScore[];
}) {
  if (!candidates.length) return <p>No candidates matched yet.</p>;

  return (
    <div className="overflow-x-auto">
      <table className="w-full text-sm">
        <thead className="bg-gray-50 border-b">
          <tr>
            <th className="text-left px-4 py-2">Name</th>
            <th className="text-left px-4 py-2">Location</th>
            <th className="text-left px-4 py-2">Experience</th>
            <th className="text-left px-4 py-2">Score</th>
          </tr>
        </thead>
        <tbody>
          {candidates.map((c) => (
            <tr key={c.id} className="border-t hover:bg-gray-50">
              <td className="px-4 py-2">{c.full_name}</td>
              <td className="px-4 py-2">{c.current_location ?? "-"}</td>
              <td className="px-4 py-2">
                {c.total_experience_years
                  ? `${c.total_experience_years} yrs`
                  : "-"}
              </td>
              <td className="px-4 py-2 font-semibold">
                {typeof c.total_score === "number"
                  ? Math.round(c.total_score)
                  : "-"}
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
