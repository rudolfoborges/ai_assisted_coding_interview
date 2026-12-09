import { ApolloClient, InMemoryCache } from "@apollo/client";

import { env } from "~/env";

export const client = new ApolloClient({
  uri: env.NEXT_PUBLIC_GRAPHQL_URL,
  cache: new InMemoryCache(),
  defaultOptions: {
    watchQuery: { fetchPolicy: "cache-and-network", errorPolicy: "none" },
    query: { fetchPolicy: "network-only", errorPolicy: "none" },
    mutate: { errorPolicy: "none" },
  },
});
