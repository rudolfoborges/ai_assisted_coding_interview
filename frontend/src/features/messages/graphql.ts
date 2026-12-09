import { gql } from "@apollo/client";

// Operations for this feature. After editing, run `make codegen` to regenerate typed hooks
// (useLatestMessagesQuery, useCreateMessageMutation) in src/generated/graphql.ts.

export const MESSAGE_FIELDS = gql`
  fragment MessageFields on Message {
    id
    content
    createdAt
  }
`;

export const LATEST_MESSAGES = gql`
  query LatestMessages($limit: Int!) {
    latestMessages(limit: $limit) {
      ...MessageFields
    }
  }
  ${MESSAGE_FIELDS}
`;

export const CREATE_MESSAGE = gql`
  mutation CreateMessage($input: CreateMessageInput!) {
    createMessage(input: $input) {
      ...MessageFields
    }
  }
  ${MESSAGE_FIELDS}
`;
