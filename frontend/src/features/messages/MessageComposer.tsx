"use client";

import { type FormEvent, useState } from "react";

import { Alert, Button, InputField } from "~/components/ui";
import {
  LatestMessagesDocument,
  useCreateMessageMutation,
} from "~/generated/graphql";
import { errorMessage } from "~/lib/errors";

const MAX_LENGTH = 255; // mirrors MESSAGE_MAX_LENGTH in the backend

export function MessageComposer() {
  const [content, setContent] = useState("");
  const [posted, setPosted] = useState(false);
  const [createMessage, { loading, error, reset }] = useCreateMessageMutation({
    refetchQueries: [LatestMessagesDocument],
    awaitRefetchQueries: true,
  });

  const trimmed = content.trim();
  const tooLong = trimmed.length > MAX_LENGTH;

  async function handleSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    if (!trimmed || tooLong) return;
    setPosted(false);
    try {
      await createMessage({ variables: { input: { content: trimmed } } });
      setContent("");
      setPosted(true);
    } catch {
      // `error` from the hook renders the message below.
    }
  }

  return (
    <form onSubmit={handleSubmit} className="space-y-3" noValidate>
      <InputField
        label="Message"
        name="content"
        placeholder="Say something nice…"
        autoComplete="off"
        value={content}
        onChange={(event) => {
          setContent(event.target.value);
          setPosted(false);
          if (error) reset();
        }}
        error={tooLong ? `Keep it under ${MAX_LENGTH} characters` : null}
        hint={`${trimmed.length}/${MAX_LENGTH}`}
      />
      <div className="flex items-center gap-3">
        <Button
          type="submit"
          loading={loading}
          disabled={!trimmed || tooLong || loading}
        >
          Post message
        </Button>
        {posted && <span className="text-sm text-emerald-700">Posted</span>}
      </div>
      {error && (
        <Alert tone="danger" title="Couldn't post the message">
          {errorMessage(error)}
        </Alert>
      )}
    </form>
  );
}
