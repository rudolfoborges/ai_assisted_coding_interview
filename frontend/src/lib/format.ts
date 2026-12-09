/**
 * Display formatting. Money arrives from the API as integer minor units (cents): never floats.
 */

const moneyFormatters = new Map<string, Intl.NumberFormat>();

export function formatMoney(cents: number, currency = "USD"): string {
  let formatter = moneyFormatters.get(currency);
  if (!formatter) {
    formatter = new Intl.NumberFormat("en-US", { style: "currency", currency });
    moneyFormatters.set(currency, formatter);
  }
  return formatter.format(cents / 100);
}

/** Parse user input like "12.34" or "1,234.5" into integer cents. Returns null when invalid. */
export function parseMoneyToCents(input: string): number | null {
  const normalized = input.replace(/[,\s$]/g, "");
  if (!/^\d+(\.\d{1,2})?$/.test(normalized)) return null;
  const [whole = "0", fraction = ""] = normalized.split(".");
  return Number(whole) * 100 + Number(fraction.padEnd(2, "0"));
}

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
