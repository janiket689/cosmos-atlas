import { Suspense } from "react";
import { SearchBar } from "@/components/SearchBar";
import { SearchResults } from "@/components/SearchResults";

export default function SearchPage({
  searchParams,
}: {
  searchParams: Promise<{ q?: string }>;
}) {
  return (
    <div className="mx-auto max-w-6xl px-4 py-10 sm:px-6 lg:px-8">
      <div className="max-w-2xl">
        <h1 className="text-3xl font-semibold tracking-tight text-slate-950 dark:text-white">
          Search
        </h1>
        <p className="mt-3 text-slate-600 dark:text-slate-300">
          Find cosmic objects by name or description.
        </p>
        <div className="mt-6">
          <Suspense fallback={<SearchFallback />}>
            <SearchBar />
          </Suspense>
        </div>
      </div>
      <Suspense
        fallback={
          <p className="mt-10 text-slate-600 dark:text-slate-300">Loading...</p>
        }
      >
        <SearchResults searchParams={searchParams} />
      </Suspense>
    </div>
  );
}

function SearchFallback() {
  return (
    <div className="h-[4.5rem] rounded-lg border border-slate-200 bg-white shadow-sm dark:border-slate-800 dark:bg-slate-950" />
  );
}
