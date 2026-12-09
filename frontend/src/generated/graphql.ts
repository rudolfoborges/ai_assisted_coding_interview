import { gql } from '@apollo/client';
import * as Apollo from '@apollo/client';
export type Maybe<T> = T | null;
export type InputMaybe<T> = Maybe<T>;
export type Exact<T extends { [key: string]: unknown }> = { [K in keyof T]: T[K] };
export type MakeOptional<T, K extends keyof T> = Omit<T, K> & { [SubKey in K]?: Maybe<T[SubKey]> };
export type MakeMaybe<T, K extends keyof T> = Omit<T, K> & { [SubKey in K]: Maybe<T[SubKey]> };
export type MakeEmpty<T extends { [key: string]: unknown }, K extends keyof T> = { [_ in K]?: never };
export type Incremental<T> = T | { [P in keyof T]?: P extends ' $fragmentName' | '__typename' ? T[P] : never };
const defaultOptions = {} as const;
/** All built-in and custom scalars, mapped to their actual values */
export type Scalars = {
  ID: { input: string; output: string; }
  String: { input: string; output: string; }
  Boolean: { input: boolean; output: boolean; }
  Int: { input: number; output: number; }
  Float: { input: number; output: number; }
  /** Date with time (isoformat) */
  DateTime: { input: string; output: string; }
  UUID: { input: string; output: string; }
};

export type CreateMessageInput = {
  content: Scalars['String']['input'];
};

export type Message = {
  __typename?: 'Message';
  content: Scalars['String']['output'];
  createdAt: Scalars['DateTime']['output'];
  id: Scalars['UUID']['output'];
};

export type Mutation = {
  __typename?: 'Mutation';
  createMessage: Message;
};


export type MutationCreateMessageArgs = {
  input: CreateMessageInput;
};

export type Query = {
  __typename?: 'Query';
  latestMessages: Array<Message>;
  message: Message;
};


export type QueryLatestMessagesArgs = {
  limit?: Scalars['Int']['input'];
};


export type QueryMessageArgs = {
  id: Scalars['UUID']['input'];
};

export type MessageFieldsFragment = { __typename?: 'Message', id: string, content: string, createdAt: string };

export type LatestMessagesQueryVariables = Exact<{
  limit: Scalars['Int']['input'];
}>;


export type LatestMessagesQuery = { __typename?: 'Query', latestMessages: Array<{ __typename?: 'Message', id: string, content: string, createdAt: string }> };

export type CreateMessageMutationVariables = Exact<{
  input: CreateMessageInput;
}>;


export type CreateMessageMutation = { __typename?: 'Mutation', createMessage: { __typename?: 'Message', id: string, content: string, createdAt: string } };

export const MessageFieldsFragmentDoc = gql`
    fragment MessageFields on Message {
  id
  content
  createdAt
}
    `;
export const LatestMessagesDocument = gql`
    query LatestMessages($limit: Int!) {
  latestMessages(limit: $limit) {
    ...MessageFields
  }
}
    ${MessageFieldsFragmentDoc}`;

/**
 * __useLatestMessagesQuery__
 *
 * To run a query within a React component, call `useLatestMessagesQuery` and pass it any options that fit your needs.
 * When your component renders, `useLatestMessagesQuery` returns an object from Apollo Client that contains loading, error, and data properties
 * you can use to render your UI.
 *
 * @param baseOptions options that will be passed into the query, supported options are listed on: https://www.apollographql.com/docs/react/api/react-hooks/#options;
 *
 * @example
 * const { data, loading, error } = useLatestMessagesQuery({
 *   variables: {
 *      limit: // value for 'limit'
 *   },
 * });
 */
export function useLatestMessagesQuery(baseOptions: Apollo.QueryHookOptions<LatestMessagesQuery, LatestMessagesQueryVariables> & ({ variables: LatestMessagesQueryVariables; skip?: boolean; } | { skip: boolean; }) ) {
        const options = {...defaultOptions, ...baseOptions}
        return Apollo.useQuery<LatestMessagesQuery, LatestMessagesQueryVariables>(LatestMessagesDocument, options);
      }
export function useLatestMessagesLazyQuery(baseOptions?: Apollo.LazyQueryHookOptions<LatestMessagesQuery, LatestMessagesQueryVariables>) {
          const options = {...defaultOptions, ...baseOptions}
          return Apollo.useLazyQuery<LatestMessagesQuery, LatestMessagesQueryVariables>(LatestMessagesDocument, options);
        }
export function useLatestMessagesSuspenseQuery(baseOptions?: Apollo.SkipToken | Apollo.SuspenseQueryHookOptions<LatestMessagesQuery, LatestMessagesQueryVariables>) {
          const options = baseOptions === Apollo.skipToken ? baseOptions : {...defaultOptions, ...baseOptions}
          return Apollo.useSuspenseQuery<LatestMessagesQuery, LatestMessagesQueryVariables>(LatestMessagesDocument, options);
        }
export type LatestMessagesQueryHookResult = ReturnType<typeof useLatestMessagesQuery>;
export type LatestMessagesLazyQueryHookResult = ReturnType<typeof useLatestMessagesLazyQuery>;
export type LatestMessagesSuspenseQueryHookResult = ReturnType<typeof useLatestMessagesSuspenseQuery>;
export type LatestMessagesQueryResult = Apollo.QueryResult<LatestMessagesQuery, LatestMessagesQueryVariables>;
export const CreateMessageDocument = gql`
    mutation CreateMessage($input: CreateMessageInput!) {
  createMessage(input: $input) {
    ...MessageFields
  }
}
    ${MessageFieldsFragmentDoc}`;
export type CreateMessageMutationFn = Apollo.MutationFunction<CreateMessageMutation, CreateMessageMutationVariables>;

/**
 * __useCreateMessageMutation__
 *
 * To run a mutation, you first call `useCreateMessageMutation` within a React component and pass it any options that fit your needs.
 * When your component renders, `useCreateMessageMutation` returns a tuple that includes:
 * - A mutate function that you can call at any time to execute the mutation
 * - An object with fields that represent the current status of the mutation's execution
 *
 * @param baseOptions options that will be passed into the mutation, supported options are listed on: https://www.apollographql.com/docs/react/api/react-hooks/#options-2;
 *
 * @example
 * const [createMessageMutation, { data, loading, error }] = useCreateMessageMutation({
 *   variables: {
 *      input: // value for 'input'
 *   },
 * });
 */
export function useCreateMessageMutation(baseOptions?: Apollo.MutationHookOptions<CreateMessageMutation, CreateMessageMutationVariables>) {
        const options = {...defaultOptions, ...baseOptions}
        return Apollo.useMutation<CreateMessageMutation, CreateMessageMutationVariables>(CreateMessageDocument, options);
      }
export type CreateMessageMutationHookResult = ReturnType<typeof useCreateMessageMutation>;
export type CreateMessageMutationResult = Apollo.MutationResult<CreateMessageMutation>;
export type CreateMessageMutationOptions = Apollo.BaseMutationOptions<CreateMessageMutation, CreateMessageMutationVariables>;