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

export class BoxOfficeMojoClient extends CrawloraClient {
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  brand(params?: OperationParamsMap["boxofficemojo-brand"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  brands(params?: OperationParamsMap["boxofficemojo-brands"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  calendar(params: OperationParamsMap["boxofficemojo-calendar"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  calendarChanges(params?: OperationParamsMap["boxofficemojo-calendar-changes"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  calendarDate(params: OperationParamsMap["boxofficemojo-calendar-date"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  dateDomestic(params: OperationParamsMap["boxofficemojo-date-domestic"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  franchise(params?: OperationParamsMap["boxofficemojo-franchise"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  franchises(params?: OperationParamsMap["boxofficemojo-franchises"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  genre(params?: OperationParamsMap["boxofficemojo-genre"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  genres(params?: OperationParamsMap["boxofficemojo-genres"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  lifetimeGrosses(params?: OperationParamsMap["boxofficemojo-lifetime-grosses"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  release(params?: OperationParamsMap["boxofficemojo-release"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  releaseGroup(params?: OperationParamsMap["boxofficemojo-release-group"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  showdown(params?: OperationParamsMap["boxofficemojo-showdown"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  showdowns(params?: OperationParamsMap["boxofficemojo-showdowns"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  title(params?: OperationParamsMap["boxofficemojo-title"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  weekendDomestic(params: OperationParamsMap["boxofficemojo-weekend-domestic"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  weekendDomesticByDistributor(params: OperationParamsMap["boxofficemojo-weekend-domestic-by-distributor"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  weekendDomesticEstimates(params: OperationParamsMap["boxofficemojo-weekend-domestic-estimates"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  yearDomestic(params: OperationParamsMap["boxofficemojo-year-domestic"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  yearWorldwide(params: OperationParamsMap["boxofficemojo-year-worldwide"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  brand(params?: OperationParamsMap["boxofficemojo-brand"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  brands(params?: OperationParamsMap["boxofficemojo-brands"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  calendar(params: OperationParamsMap["boxofficemojo-calendar"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  calendarChanges(params?: OperationParamsMap["boxofficemojo-calendar-changes"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  calendarDate(params: OperationParamsMap["boxofficemojo-calendar-date"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  dateDomestic(params: OperationParamsMap["boxofficemojo-date-domestic"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  franchise(params?: OperationParamsMap["boxofficemojo-franchise"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  franchises(params?: OperationParamsMap["boxofficemojo-franchises"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  genre(params?: OperationParamsMap["boxofficemojo-genre"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  genres(params?: OperationParamsMap["boxofficemojo-genres"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  lifetimeGrosses(params?: OperationParamsMap["boxofficemojo-lifetime-grosses"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  release(params?: OperationParamsMap["boxofficemojo-release"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  releaseGroup(params?: OperationParamsMap["boxofficemojo-release-group"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  showdown(params?: OperationParamsMap["boxofficemojo-showdown"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  showdowns(params?: OperationParamsMap["boxofficemojo-showdowns"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  title(params?: OperationParamsMap["boxofficemojo-title"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  weekendDomestic(params: OperationParamsMap["boxofficemojo-weekend-domestic"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  weekendDomesticByDistributor(params: OperationParamsMap["boxofficemojo-weekend-domestic-by-distributor"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  weekendDomesticEstimates(params: OperationParamsMap["boxofficemojo-weekend-domestic-estimates"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  yearDomestic(params: OperationParamsMap["boxofficemojo-year-domestic"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  yearWorldwide(params: OperationParamsMap["boxofficemojo-year-worldwide"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;

  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  brand(...args: OperationRequestArgs<"boxofficemojo-brand">): Promise<OperationResponseMap["boxofficemojo-brand"]>;
  brands(...args: OperationRequestArgs<"boxofficemojo-brands">): Promise<OperationResponseMap["boxofficemojo-brands"]>;
  calendar(...args: OperationRequestArgs<"boxofficemojo-calendar">): Promise<OperationResponseMap["boxofficemojo-calendar"]>;
  calendarChanges(...args: OperationRequestArgs<"boxofficemojo-calendar-changes">): Promise<OperationResponseMap["boxofficemojo-calendar-changes"]>;
  calendarDate(...args: OperationRequestArgs<"boxofficemojo-calendar-date">): Promise<OperationResponseMap["boxofficemojo-calendar-date"]>;
  dateDomestic(...args: OperationRequestArgs<"boxofficemojo-date-domestic">): Promise<OperationResponseMap["boxofficemojo-date-domestic"]>;
  franchise(...args: OperationRequestArgs<"boxofficemojo-franchise">): Promise<OperationResponseMap["boxofficemojo-franchise"]>;
  franchises(...args: OperationRequestArgs<"boxofficemojo-franchises">): Promise<OperationResponseMap["boxofficemojo-franchises"]>;
  genre(...args: OperationRequestArgs<"boxofficemojo-genre">): Promise<OperationResponseMap["boxofficemojo-genre"]>;
  genres(...args: OperationRequestArgs<"boxofficemojo-genres">): Promise<OperationResponseMap["boxofficemojo-genres"]>;
  lifetimeGrosses(...args: OperationRequestArgs<"boxofficemojo-lifetime-grosses">): Promise<OperationResponseMap["boxofficemojo-lifetime-grosses"]>;
  release(...args: OperationRequestArgs<"boxofficemojo-release">): Promise<OperationResponseMap["boxofficemojo-release"]>;
  releaseGroup(...args: OperationRequestArgs<"boxofficemojo-release-group">): Promise<OperationResponseMap["boxofficemojo-release-group"]>;
  showdown(...args: OperationRequestArgs<"boxofficemojo-showdown">): Promise<OperationResponseMap["boxofficemojo-showdown"]>;
  showdowns(...args: OperationRequestArgs<"boxofficemojo-showdowns">): Promise<OperationResponseMap["boxofficemojo-showdowns"]>;
  title(...args: OperationRequestArgs<"boxofficemojo-title">): Promise<OperationResponseMap["boxofficemojo-title"]>;
  weekendDomestic(...args: OperationRequestArgs<"boxofficemojo-weekend-domestic">): Promise<OperationResponseMap["boxofficemojo-weekend-domestic"]>;
  weekendDomesticByDistributor(...args: OperationRequestArgs<"boxofficemojo-weekend-domestic-by-distributor">): Promise<OperationResponseMap["boxofficemojo-weekend-domestic-by-distributor"]>;
  weekendDomesticEstimates(...args: OperationRequestArgs<"boxofficemojo-weekend-domestic-estimates">): Promise<OperationResponseMap["boxofficemojo-weekend-domestic-estimates"]>;
  yearDomestic(...args: OperationRequestArgs<"boxofficemojo-year-domestic">): Promise<OperationResponseMap["boxofficemojo-year-domestic"]>;
  yearWorldwide(...args: OperationRequestArgs<"boxofficemojo-year-worldwide">): Promise<OperationResponseMap["boxofficemojo-year-worldwide"]>;
}
export { BoxOfficeMojoClient as Client };
export const operations: Record<string, OperationDefinition>;
export const groups: Record<string, Record<string, string>>;
export const operationCount: number;
export const OperationIds: Readonly<Record<string, OperationId>>;
export const VERSION: string;
export * from "./types.js";
export default BoxOfficeMojoClient;
