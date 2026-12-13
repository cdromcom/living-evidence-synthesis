"use client";

import { useId, useMemo, useState } from "react";
import Fuse from "fuse.js";
import type { NodeType } from "@/lib/data-shared";
import type { SearchIndexEntry } from "@/lib/searchIndex";
import { NODE_TYPE_LABELS } from "@/lib/ui";
import NodeTypeBadge from "./NodeTypeBadge";

export default function NodePicker({
  nodes,
  label,
  hint,
  targetType,
  value,
  onChange,
  inputId: inputIdProp,
  error,
}: {
  /** Every node (id, type, title), from useSearchIndex() in the parent form. */
  nodes: SearchIndexEntry[];
  label: string;
  hint: string;
  targetType: NodeType;
  value: string[];
  onChange: (ids: string[]) => void;
  /** Lets the parent form move focus here when this required field is empty. */
  inputId?: string;
  /** Shown under the field after a submit attempt finds it empty. */
  error?: string;
}) {
  const [query, setQuery] = useState("");
  const generatedId = useId();
  const inputId = inputIdProp ?? generatedId;
  const errorId = `${inputId}-error`;
  const candidates = useMemo(
    () => nodes.filter((n) => n.type === targetType),
    [nodes, targetType]
  );
  const fuse = useMemo(
    () => new Fuse(candidates, { keys: ["title", "id"], threshold: 0.35 }),
    [candidates]
  );
  const results = useMemo(() => {
    if (!query.trim()) return [];
    return fuse.search(query).slice(0, 6);
  }, [fuse, query]);

  function add(id: string) {
    if (!value.includes(id)) onChange([...value, id]);
    setQuery("");
  }
  function remove(id: string) {
    onChange(value.filter((v) => v !== id));
  }

  return (
    <div>
      <label htmlFor={inputId} className="block text-xs font-semibold text-muted-ink">
        {label}
      </label>
      <p className="mt-0.5 text-xs text-muted-ink">{hint}</p>

      {value.length > 0 && (
        <ul className="mt-2 flex flex-wrap gap-1.5">
          {value.map((id) => {
            const node = nodes.find((n) => n.id === id);
            return (
              <li
                key={id}
                className="flex items-center gap-1.5 rounded-full border border-border bg-muted-surface px-2 py-1 text-xs"
              >
                <span className="mono" title={node ? `${NODE_TYPE_LABELS[node.type]} node ${id}` : undefined}>{id}</span>
                <span className="max-w-[16rem] truncate">{node?.title}</span>
                <button
                  type="button"
                  onClick={() => remove(id)}
                  aria-label={`Remove ${id}`}
                  className="text-muted-ink hover:text-destructive"
                >
                  ×
                </button>
              </li>
            );
          })}
        </ul>
      )}

      <div className="relative mt-2">
        <input
          id={inputId}
          type="text"
          value={query}
          onChange={(e) => setQuery(e.target.value)}
          placeholder={`Search ${NODE_TYPE_LABELS[targetType].toLowerCase()} nodes by title…`}
          aria-invalid={error ? true : undefined}
          aria-describedby={error ? errorId : undefined}
          className="w-full rounded-md border border-border bg-paper px-3 py-1.5 text-sm text-ink placeholder:text-muted-ink focus:border-forest focus:outline-none focus:ring-1 focus:ring-forest"
        />
        {results.length > 0 && (
          <ul className="absolute z-20 mt-1 w-full overflow-hidden rounded-md border border-border bg-card shadow-sm">
            {results.map((r) => (
              <li key={r.item.id}>
                <button
                  type="button"
                  onClick={() => add(r.item.id)}
                  className="flex w-full items-center gap-2 px-3 py-2 text-left text-sm hover:bg-muted-surface"
                >
                  <NodeTypeBadge type={r.item.type} />
                  <span className="mono text-xs text-muted-ink" title={`${NODE_TYPE_LABELS[r.item.type]} node ${r.item.id}`}>{r.item.id}</span>
                  <span className="truncate">{r.item.title}</span>
                </button>
              </li>
            ))}
          </ul>
        )}
      </div>
      {error && (
        <p id={errorId} className="mt-1 text-xs font-medium text-destructive">
          {error}
        </p>
      )}
    </div>
  );
}
