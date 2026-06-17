"use client";

import Link from "next/link";
import { use } from "react";
import { useQuery } from "@tanstack/react-query";
import { getNearby } from "@/lib/api";

export function NearbyObjects({
  params,
}: {
  params: Promise<{ entity: string; id: string }>;
}) {
  const { entity, id } = use(params);
  const { data, isLoading, isError } = useQuery({
    queryKey: ["nearby", entity, id],
    queryFn: () => getNearby(entity, id),
  });

  return (
    <section className="rounded-lg border border-slate-200 bg-white p-6 shadow-sm dark:border-slate-800 dark:bg-slate-950">
      <h2 className="text-lg font-semibold text-slate-950 dark:text-white">
        Nearby Objects
      </h2>
      {isLoading ? (
        <p className="mt-4 text-sm text-slate-600 dark:text-slate-300">
          Loading nearby objects...
        </p>
      ) : null}
      {isError ? (
        <p className="mt-4 text-sm text-red-600 dark:text-red-300">
          Nearby objects could not be loaded.
        </p>
      ) : null}
      {!isLoading && !isError && !data?.length ? (
        <p className="mt-4 text-sm text-slate-600 dark:text-slate-300">
          No nearby objects found.
        </p>
      ) : null}
      {data?.length ? (
        <div className="mt-4 grid gap-3 sm:grid-cols-2">
          {data.map((item) => (
            <Link
              key={`${item.entity_type}-${item.id}-${item.relationship}`}
              href={`/object/${item.entity_type}/${item.id}`}
              className="rounded-md border border-slate-200 p-4 transition hover:border-teal-300 dark:border-slate-800 dark:hover:border-teal-700"
            >
              <p className="font-medium text-slate-950 dark:text-white">
                {item.name}
              </p>
              <p className="mt-1 text-xs uppercase tracking-wide text-slate-500 dark:text-slate-400">
                {item.entity_type} / {item.relationship}
              </p>
            </Link>
          ))}
        </div>
      ) : null}
    </section>
  );
}
