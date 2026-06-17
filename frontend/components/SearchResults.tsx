"use client";

import Link from "next/link";
import { use } from "react";
import { useQuery } from "@tanstack/react-query";
import { searchObjects } from "@/lib/api";

export function SearchResults({
  searchParams,
}: {
  searchParams: Promise<{ q?: string }>;
}) {
  const { q = "" } = use(searchParams);
  const query = q.trim();
  const { data, isLoading, isError } = useQuery({
    queryKey: ["search", query],
    queryFn: () => searchObjects(query),
    enabled: query.length > 0,
  });

  if (!query) {
    return (
      <p className="mt-10 text-slate-600 dark:text-slate-300">
        Enter a search term to begin.
      </p>
    );
  }

  if (isLoading) {
    return <p className="mt-10 text-slate-600 dark:text-slate-300">Loading...</p>;
  }

  if (isError) {
    return (
      <p className="mt-10 text-red-600 dark:text-red-300">
        Search failed. Check that the backend is running.
      </p>
    );
  }

  if (!data?.length) {
    return (
      <p className="mt-10 text-slate-600 dark:text-slate-300">
        No matching objects found.
      </p>
    );
  }

  return (
    <div className="mt-10 grid gap-4 sm:grid-cols-2 lg:grid-cols-3">
      {data.map((result) => (
        <Link
          key={`${result.entity_type}-${result.id}`}
          href={`/object/${result.entity_type}/${result.id}`}
          className="rounded-lg border border-slate-200 bg-white p-5 shadow-sm transition hover:-translate-y-0.5 hover:shadow-md dark:border-slate-800 dark:bg-slate-950"
        >
          <div className="flex items-start justify-between gap-4">
            <h2 className="font-semibold text-slate-950 dark:text-white">
              {result.name}
            </h2>
            <span className="rounded-full bg-teal-50 px-2.5 py-1 text-xs font-medium text-teal-700 dark:bg-teal-400/10 dark:text-teal-200">
              {result.entity_type}
            </span>
          </div>
          <p className="mt-3 line-clamp-4 text-sm leading-6 text-slate-600 dark:text-slate-300">
            {result.description ?? "No description available."}
          </p>
        </Link>
      ))}
    </div>
  );
}
