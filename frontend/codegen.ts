import type { CodegenConfig } from "@graphql-codegen/cli";

// Reads the SDL exported by the backend (no running server needed). Run via `make codegen`.
const config: CodegenConfig = {
  schema: "../backend-python/schema.graphql",
  documents: ["src/**/*.{ts,tsx}", "!src/generated/**"],
  generates: {
    "./src/generated/graphql.ts": {
      plugins: [
        "typescript",
        "typescript-operations",
        "typescript-react-apollo",
      ],
      config: {
        withHooks: true,
        withComponent: false,
        withHOC: false,
        avoidOptionals: { field: true },
        scalars: {
          DateTime: "string",
          UUID: "string",
        },
      },
    },
  },
};

export default config;
