"use client";

import { useParams } from "next/navigation";

export default function CandidateDetailPage() {
  const params = useParams();
  const candidateId = params.candidateId;

  return (
    <div>
      <h1 className="text-2xl font-semibold">Candidate {String(candidateId)}</h1>
      <p className="text-sm text-gray-500">Detail view coming soon.</p>
    </div>
  );
}
