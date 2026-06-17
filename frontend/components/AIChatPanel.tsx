"use client";

import { FormEvent, use, useState } from "react";
import { useMutation } from "@tanstack/react-query";
import { askAI } from "@/lib/api";

export function AIChatPanel({
  params,
}: {
  params: Promise<{ entity: string; id: string }>;
}) {
  const { entity, id } = use(params);
  const [question, setQuestion] = useState("");
  const mutation = useMutation({
    mutationFn: askAI,
  });

  function handleSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    const trimmedQuestion = question.trim();

    if (!trimmedQuestion) {
      return;
    }

    mutation.mutate({
      entity_type: entity,
      entity_id: id,
      question: trimmedQuestion,
    });
  }

  return (
    <aside className="rounded-lg border border-slate-200 bg-white p-5 shadow-sm dark:border-slate-800 dark:bg-slate-950 lg:sticky lg:top-6 lg:self-start">
      <h2 className="text-lg font-semibold text-slate-950 dark:text-white">
        Ask AI
      </h2>
      <form onSubmit={handleSubmit} className="mt-4 space-y-3">
        <textarea
          value={question}
          onChange={(event) => setQuestion(event.target.value)}
          rows={5}
          placeholder="Why is this object interesting?"
          className="w-full resize-none rounded-md border border-slate-200 bg-white p-3 text-sm text-slate-950 outline-none focus:border-teal-400 dark:border-slate-800 dark:bg-slate-900 dark:text-white"
        />
        <button
          type="submit"
          disabled={mutation.isPending}
          className="w-full rounded-md bg-teal-600 px-4 py-3 text-sm font-semibold text-white transition hover:bg-teal-500 disabled:cursor-not-allowed disabled:opacity-60"
        >
          {mutation.isPending ? "Thinking..." : "Ask"}
        </button>
      </form>
      {mutation.isError ? (
        <p className="mt-4 text-sm text-red-600 dark:text-red-300">
          AI request failed. Check that Ollama and the backend are running.
        </p>
      ) : null}
      {mutation.data ? (
        <div className="mt-5 rounded-md bg-slate-50 p-4 dark:bg-slate-900">
          <p className="text-xs font-medium uppercase tracking-wide text-slate-500 dark:text-slate-400">
            {mutation.data.model}
          </p>
          <p className="mt-3 text-sm leading-6 text-slate-700 dark:text-slate-200">
            {mutation.data.answer}
          </p>
        </div>
      ) : null}
    </aside>
  );
}
