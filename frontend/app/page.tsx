export default function DashboardPage() {
  // TODO: fetch /api/v1/dashboard
  return (
    <div>
      <h1 className="text-2xl font-semibold mb-4">Dashboard</h1>
      <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
        <div className="rounded-xl border p-4 bg-white shadow-sm">
          <p className="text-sm text-gray-500">Resumes Parsed</p>
          <p className="text-2xl font-bold mt-2">0</p>
        </div>
        <div className="rounded-xl border p-4 bg-white shadow-sm">
          <p className="text-sm text-gray-500">Jobs</p>
          <p className="text-2xl font-bold mt-2">0</p>
        </div>
        <div className="rounded-xl border p-4 bg-white shadow-sm">
          <p className="text-sm text-gray-500">Time Saved (hrs)</p>
          <p className="text-2xl font-bold mt-2">0</p>
        </div>
      </div>
    </div>
  );
}
