/** Display formatting for API timestamps (ISO-8601 UTC), shown in the user's locale. */

const dateTimeFormatter = new Intl.DateTimeFormat("en-US", {
  dateStyle: "medium",
  timeStyle: "short",
});

export function formatDateTime(iso: string): string {
  return dateTimeFormatter.format(new Date(iso));
}

const relativeFormatter = new Intl.RelativeTimeFormat("en-US", {
  numeric: "auto",
});

export function formatRelative(iso: string, now: Date = new Date()): string {
  const seconds = Math.round((new Date(iso).getTime() - now.getTime()) / 1000);
  const abs = Math.abs(seconds);
  if (abs < 60) return relativeFormatter.format(seconds, "second");
  if (abs < 3600)
    return relativeFormatter.format(Math.round(seconds / 60), "minute");
  if (abs < 86400)
    return relativeFormatter.format(Math.round(seconds / 3600), "hour");
  if (abs < 7 * 86400)
    return relativeFormatter.format(Math.round(seconds / 86400), "day");
  return formatDateTime(iso);
}
