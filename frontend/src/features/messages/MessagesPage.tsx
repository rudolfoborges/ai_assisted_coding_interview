"use client";

import { AppShell, Card, CardBody, CardHeader } from "~/components/ui";

import { MessageComposer } from "./MessageComposer";
import { MessageList } from "./MessageList";

export function MessagesPage() {
  return (
    <AppShell
      title="Messages"
      description="A minimal vertical slice: form → GraphQL → DB → list."
    >
      <div className="grid gap-6 md:grid-cols-[1fr_1.4fr]">
        <Card className="h-fit">
          <CardHeader title="New message" />
          <CardBody>
            <MessageComposer />
          </CardBody>
        </Card>
        <Card>
          <CardHeader title="Recent" description="Newest first" />
          <MessageList />
        </Card>
      </div>
    </AppShell>
  );
}
