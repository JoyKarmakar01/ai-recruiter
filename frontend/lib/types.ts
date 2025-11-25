export type Job = {
  id: number;
  title: string;
  location?: string | null;
  status: string;
  created_at: string;
};

export type CandidateWithScore = {
  id: number;
  full_name: string;
  email?: string | null;
  total_experience_years?: number | null;
  current_location?: string | null;
  total_score?: number | null;
};
