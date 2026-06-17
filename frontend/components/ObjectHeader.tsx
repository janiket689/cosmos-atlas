"use client";

import { use } from "react";
import { useQuery } from "@tanstack/react-query";
import { getObject } from "@/lib/api";

export function ObjectHeader({
  params,
}: {
  params: Promise<{ entity: string; id: string }>;
}) {
  const { entity, id } = use(params);
  const { data, isLoading, isError } = useQuery({
    queryKey: ["object", entity, id],
    queryFn: () => getObject(entity, id),
  });

  if (isLoading) {
    return <Panel>Loading object...</Panel>;
  }

  if (isError || !data) {
    return <Panel>Object could not be loaded.</Panel>;
  }

  const facts = [
    ["Type", data.entity_type],
    ["Planet class", data.planet_type],
    ["Spectral type", data.spectral_type],
    ["Galaxy type", data.galaxy_type],
    ["Mass", data.mass_solar ? `${data.mass_solar} solar masses` : null],
    ["Distance", data.distance_ly ? `${data.distance_ly} ly` : null],
  ].filter(([, value]) => value);

  return (
    <section className="rounded-lg border border-slate-200 bg-white p-6 shadow-sm dark:border-slate-800 dark:bg-slate-950">
      <div className="flex flex-col gap-4 sm:flex-row sm:items-start sm:justify-between">
        <div>
          <p className="text-sm font-medium uppercase tracking-[0.18em] text-teal-600 dark:text-teal-300">
            {data.entity_type}
          </p>
          <h1 className="mt-3 text-3xl font-semibold tracking-tight text-slate-950 dark:text-white">
            {data.name}
          </h1>
        </div>
      </div>
      <p className="mt-5 leading-7 text-slate-600 dark:text-slate-300">
        {data.description ?? "No description available."}
      </p>
      {facts.length > 0 ? (
        <dl className="mt-6 grid gap-3 sm:grid-cols-2">
          {facts.map(([label, value]) => (
            <div
              key={label}
              className="rounded-md bg-slate-50 p-3 dark:bg-slate-900"
            >
              <dt className="text-xs font-medium uppercase tracking-wide text-slate-500 dark:text-slate-400">
                {label}
              </dt>
              <dd className="mt-1 text-sm font-medium text-slate-950 dark:text-white">
                {value}
              </dd>
            </div>
          ))}
        </dl>
      ) : null}
    </section>
  );
}

function Panel({ children }: { children: React.ReactNode }) {
  return (
    <section className="rounded-lg border border-slate-200 bg-white p-6 text-slate-600 shadow-sm dark:border-slate-800 dark:bg-slate-950 dark:text-slate-300">
      {children}
    </section>
  );
}
