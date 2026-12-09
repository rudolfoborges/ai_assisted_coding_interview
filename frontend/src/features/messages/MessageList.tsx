"use client";

import { EmptyState, ErrorState, SkeletonRows } from "~/components/ui";
import { useLatestMessagesQuery } from "~/generated/graphql";
import { errorMessage } from "~/lib/errors";
import { formatDateTime, formatRelative } from "~/lib/format";

export function MessageList({ limit = 20 }: { limit?: number }) {
  const { data, loading, error, refetch } = useLatestMessagesQuery({
    variables: { limit },
  });

  // Every list handles the same three states before rendering data: loading, error, empty.
  if (loading && !data) return <SkeletonRows rows={3} />;
  if (error)
    return (
      <ErrorState
        message={errorMessage(error)}
        onRetry={() => void refetch()}
      />
    );

  const messages = data?.latestMessages ?? [];
  if (messages.length === 0) {
    return (
      <EmptyState
        title="No messages yet"
        description="Post the first one using the form."
      />
    );
  }

  return (
    <ul aria-label="Messages" className="divide-y divide-zinc-100">
      {messages.map((message) => (
        <li
          key={message.id}
          className="flex items-start justify-between gap-4 px-5 py-3"
        >
          <p className="text-sm text-zinc-900">{message.content}</p>
          <time
            dateTime={message.createdAt}
            title={formatDateTime(message.createdAt)}
            className="shrink-0 text-xs text-zinc-500"
          >
            {formatRelative(message.createdAt)}
          </time>
        </li>
      ))}
    </ul>
  );
}
