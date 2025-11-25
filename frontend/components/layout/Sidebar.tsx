import Link from "next/link";

export default function Sidebar() {
  return (
    <aside className="w-60 border-r bg-white flex flex-col">
      <div className="px-4 py-4 border-b">
        <span className="font-bold text-lg">AI Recruiter</span>
      </div>
      <nav className="flex-1 px-4 py-4 space-y-2 text-sm">
        <Link href="/" className="block py-2 hover:text-black text-gray-600">
          Dashboard
        </Link>
        <Link href="/jobs" className="block py-2 hover:text-black text-gray-600">
          Jobs
        </Link>
      </nav>
    </aside>
  );
}
