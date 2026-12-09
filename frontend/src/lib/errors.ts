import { ApolloError } from "@apollo/client";

/** Human-readable message for any error thrown by Apollo, fetch or our own code. */
export function errorMessage(error: unknown): string {
  if (error instanceof ApolloError) {
    const first = error.graphQLErrors[0];
    if (first) return first.message;
    if (error.networkError)
      return "Can't reach the server. Is the backend running?";
    return error.message;
  }
  if (error instanceof Error) return error.message;
  return "Something went wrong";
}

/** The backend's error code (extensions.code), e.g. "validation_error" or "not_found". */
export function errorCode(error: unknown): string | undefined {
  if (error instanceof ApolloError) {
    const code = error.graphQLErrors[0]?.extensions?.code;
    return typeof code === "string" ? code : undefined;
  }
  return undefined;
}
