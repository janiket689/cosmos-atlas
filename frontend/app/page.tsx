import { Suspense } from "react";
import Link from "next/link";
import { SearchBar } from "@/components/SearchBar";

export default function HomePage() {
  return (
    <section className="mx-auto flex min-h-[calc(100vh-73px)] max-w-6xl flex-col justify-center px-4 py-16 sm:px-6 lg:px-8">
      <div className="max-w-3xl">
        <p className="text-sm font-semibold uppercase tracking-[0.22em] text-teal-600 dark:text-teal-300">
          Stellar maps, local data
        </p>
        <h1 className="mt-5 text-4xl font-semibold tracking-tight text-slate-950 dark:text-white sm:text-6xl">
          Explore planets, stars, galaxies, and black holes.
        </h1>
        <p className="mt-6 max-w-2xl text-lg leading-8 text-slate-600 dark:text-slate-300">
          Search the atlas, inspect nearby relationships, and ask focused
          questions about each object.
        </p>
      </div>
      <div className="mt-10 max-w-2xl">
        <Suspense fallback={<SearchFallback />}>
          <SearchBar />
        </Suspense>
      </div>
      <div className="mt-5">
        <Link
          href="/explore"
          className="inline-flex min-h-11 items-center rounded-md bg-teal-600 px-5 text-sm font-semibold text-white transition hover:bg-teal-500"
        >
          Explore Universe
        </Link>
      </div>
    </section>
  );
}

function SearchFallback() {
  return (
    <div className="h-[4.5rem] rounded-lg border border-slate-200 bg-white shadow-sm dark:border-slate-800 dark:bg-slate-950" />
  );
}
