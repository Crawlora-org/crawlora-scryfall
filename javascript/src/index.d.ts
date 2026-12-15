import type {
  CrawloraGeneratedGroups,
  OperationId,
  OperationParamsMap,
  OperationRequestArgs,
  OperationResponseMap
} from "./types.js";

export type CrawloraParams = Record<string, unknown>;
export type CrawloraLogEvent = { event: string; [key: string]: unknown };
export interface CrawloraRequestContext { operationId: string; method: string; url: string; headers: Record<string, string> }
export type CrawloraBeforeRequest = (ctx: CrawloraRequestContext) => void | Promise<void>;
export type CrawloraAfterResponse = (operationId: string, status: number, headers: Record<string, string>, body: unknown) => unknown;

export interface CrawloraClientOptions {
  apiKey?: string;
  jwtToken?: string;
  baseUrl?: string;
  timeout?: number;
  retries?: number;
  retryDelay?: number;
  maxRetryDelay?: number;
  retryStatuses?: Iterable<number>;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
  onRetry?: (attempt: number, error: CrawloraError, delay: number) => void;
  requestId?: boolean;
  idempotencyKeys?: boolean;
  rateLimit?: number;
  maxConcurrency?: number;
  logger?: (event: CrawloraLogEvent) => void;
  beforeRequest?: CrawloraBeforeRequest | Iterable<CrawloraBeforeRequest>;
  afterResponse?: CrawloraAfterResponse | Iterable<CrawloraAfterResponse>;
  headers?: Record<string, string>;
  userAgent?: string | false;
  fetch?: typeof globalThis.fetch;
}

export interface CrawloraRequestOptions {
  headers?: Record<string, string>;
  responseType?: "auto" | "json" | "text" | "stream";
  timeout?: number;
  signal?: AbortSignal;
  retries?: number;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
}

export interface OperationDefinition {
  id: string; method: string; path: string; pathParams: string[];
  queryParams: Array<{ name: string; in?: "query"; collectionFormat?: string; type?: string; required?: boolean; enum?: string[] }>;
  formParams: Array<{ name: string; in?: "formData"; type?: string; required?: boolean; enum?: string[] }>;
  bodyParam?: string; bodyRequired?: boolean; consumes: string[]; produces: string[]; security: string[];
  paginatable?: boolean; cursorParams?: string[];
}

export class CrawloraError extends Error {
  status: number; code?: number; body: unknown; headers: Record<string, string>;
  response?: Response; cause?: unknown; retryable?: boolean; requestId?: string;
}
export class CrawloraClientError extends CrawloraError {}
export class CrawloraServerError extends CrawloraError {}
export class CrawloraNetworkError extends CrawloraError {}

export interface CrawloraPaginateOptions extends CrawloraRequestOptions {
  pageParam?: string; cursorParam?: string; nextCursor?: (page: unknown) => unknown;
  start?: unknown; step?: number; maxPages?: number;
}
export interface CrawloraPaginateItemsOptions extends CrawloraPaginateOptions {
  items?: (page: unknown) => Iterable<unknown>;
}

export class CrawloraClient {
  constructor(options?: CrawloraClientOptions);
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  paginate<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateOptions): AsyncGenerator<OperationResponseMap[I], void, unknown>;
  paginateItems<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateItemsOptions): AsyncGenerator<unknown, void, unknown>;
  [group: string]: unknown;
}
export interface CrawloraClient extends CrawloraGeneratedGroups {}

export class ScryfallClient extends CrawloraClient {
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  bulkIndex(params?: OperationParamsMap["scryfall-bulk-index"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  bulk(params?: OperationParamsMap["scryfall-bulk"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  autocomplete(params: OperationParamsMap["scryfall-autocomplete"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  collection(params: OperationParamsMap["scryfall-collection"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  card(params: OperationParamsMap["scryfall-card"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  manifest(params?: OperationParamsMap["scryfall-manifest"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  named(params?: OperationParamsMap["scryfall-named"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  random(params?: OperationParamsMap["scryfall-random"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  rulings(params: OperationParamsMap["scryfall-rulings"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  search(params: OperationParamsMap["scryfall-search"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  advancedFilters(params?: OperationParamsMap["scryfall-advanced-filters"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  catalog(params: OperationParamsMap["scryfall-catalog"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  filters(params?: OperationParamsMap["scryfall-filters"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  migrations(params?: OperationParamsMap["scryfall-migrations"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  migration(params: OperationParamsMap["scryfall-migration"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  sets(params?: OperationParamsMap["scryfall-sets"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  set(params: OperationParamsMap["scryfall-set"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  symbology(params?: OperationParamsMap["scryfall-symbology"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  parseMana(params: OperationParamsMap["scryfall-parse-mana"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  taggerFilters(params?: OperationParamsMap["scryfall-tagger-filters"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  printingTag(params: OperationParamsMap["scryfall-printing-tag"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  tags(params: OperationParamsMap["scryfall-tags"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  bulkIndex(params?: OperationParamsMap["scryfall-bulk-index"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  bulk(params?: OperationParamsMap["scryfall-bulk"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  autocomplete(params: OperationParamsMap["scryfall-autocomplete"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  collection(params: OperationParamsMap["scryfall-collection"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  card(params: OperationParamsMap["scryfall-card"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  manifest(params?: OperationParamsMap["scryfall-manifest"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  named(params?: OperationParamsMap["scryfall-named"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  random(params?: OperationParamsMap["scryfall-random"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  rulings(params: OperationParamsMap["scryfall-rulings"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  search(params: OperationParamsMap["scryfall-search"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  advancedFilters(params?: OperationParamsMap["scryfall-advanced-filters"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  catalog(params: OperationParamsMap["scryfall-catalog"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  filters(params?: OperationParamsMap["scryfall-filters"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  migrations(params?: OperationParamsMap["scryfall-migrations"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  migration(params: OperationParamsMap["scryfall-migration"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  sets(params?: OperationParamsMap["scryfall-sets"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  set(params: OperationParamsMap["scryfall-set"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  symbology(params?: OperationParamsMap["scryfall-symbology"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  parseMana(params: OperationParamsMap["scryfall-parse-mana"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  taggerFilters(params?: OperationParamsMap["scryfall-tagger-filters"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  printingTag(params: OperationParamsMap["scryfall-printing-tag"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  tags(params: OperationParamsMap["scryfall-tags"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;

  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  bulkIndex(...args: OperationRequestArgs<"scryfall-bulk-index">): Promise<OperationResponseMap["scryfall-bulk-index"]>;
  bulk(...args: OperationRequestArgs<"scryfall-bulk">): Promise<OperationResponseMap["scryfall-bulk"]>;
  autocomplete(...args: OperationRequestArgs<"scryfall-autocomplete">): Promise<OperationResponseMap["scryfall-autocomplete"]>;
  collection(...args: OperationRequestArgs<"scryfall-collection">): Promise<OperationResponseMap["scryfall-collection"]>;
  card(...args: OperationRequestArgs<"scryfall-card">): Promise<OperationResponseMap["scryfall-card"]>;
  manifest(...args: OperationRequestArgs<"scryfall-manifest">): Promise<OperationResponseMap["scryfall-manifest"]>;
  named(...args: OperationRequestArgs<"scryfall-named">): Promise<OperationResponseMap["scryfall-named"]>;
  random(...args: OperationRequestArgs<"scryfall-random">): Promise<OperationResponseMap["scryfall-random"]>;
  rulings(...args: OperationRequestArgs<"scryfall-rulings">): Promise<OperationResponseMap["scryfall-rulings"]>;
  search(...args: OperationRequestArgs<"scryfall-search">): Promise<OperationResponseMap["scryfall-search"]>;
  advancedFilters(...args: OperationRequestArgs<"scryfall-advanced-filters">): Promise<OperationResponseMap["scryfall-advanced-filters"]>;
  catalog(...args: OperationRequestArgs<"scryfall-catalog">): Promise<OperationResponseMap["scryfall-catalog"]>;
  filters(...args: OperationRequestArgs<"scryfall-filters">): Promise<OperationResponseMap["scryfall-filters"]>;
  migrations(...args: OperationRequestArgs<"scryfall-migrations">): Promise<OperationResponseMap["scryfall-migrations"]>;
  migration(...args: OperationRequestArgs<"scryfall-migration">): Promise<OperationResponseMap["scryfall-migration"]>;
  sets(...args: OperationRequestArgs<"scryfall-sets">): Promise<OperationResponseMap["scryfall-sets"]>;
  set(...args: OperationRequestArgs<"scryfall-set">): Promise<OperationResponseMap["scryfall-set"]>;
  symbology(...args: OperationRequestArgs<"scryfall-symbology">): Promise<OperationResponseMap["scryfall-symbology"]>;
  parseMana(...args: OperationRequestArgs<"scryfall-parse-mana">): Promise<OperationResponseMap["scryfall-parse-mana"]>;
  taggerFilters(...args: OperationRequestArgs<"scryfall-tagger-filters">): Promise<OperationResponseMap["scryfall-tagger-filters"]>;
  printingTag(...args: OperationRequestArgs<"scryfall-printing-tag">): Promise<OperationResponseMap["scryfall-printing-tag"]>;
  tags(...args: OperationRequestArgs<"scryfall-tags">): Promise<OperationResponseMap["scryfall-tags"]>;
}
export { ScryfallClient as Client };
export const operations: Record<string, OperationDefinition>;
export const groups: Record<string, Record<string, string>>;
export const operationCount: number;
export const OperationIds: Readonly<Record<string, OperationId>>;
export const VERSION: string;
export * from "./types.js";
export default ScryfallClient;
