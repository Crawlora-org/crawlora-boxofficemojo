import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class BoxOfficeMojoClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-boxofficemojo-js/0.1.0" });
    this["brand"] = (...args) => this.request("boxofficemojo-brand", ...args);
    this["brands"] = (...args) => this.request("boxofficemojo-brands", ...args);
    this["calendar"] = (...args) => this.request("boxofficemojo-calendar", ...args);
    this["calendarChanges"] = (...args) => this.request("boxofficemojo-calendar-changes", ...args);
    this["calendarDate"] = (...args) => this.request("boxofficemojo-calendar-date", ...args);
    this["dateDomestic"] = (...args) => this.request("boxofficemojo-date-domestic", ...args);
    this["franchise"] = (...args) => this.request("boxofficemojo-franchise", ...args);
    this["franchises"] = (...args) => this.request("boxofficemojo-franchises", ...args);
    this["genre"] = (...args) => this.request("boxofficemojo-genre", ...args);
    this["genres"] = (...args) => this.request("boxofficemojo-genres", ...args);
    this["lifetimeGrosses"] = (...args) => this.request("boxofficemojo-lifetime-grosses", ...args);
    this["release"] = (...args) => this.request("boxofficemojo-release", ...args);
    this["releaseGroup"] = (...args) => this.request("boxofficemojo-release-group", ...args);
    this["showdown"] = (...args) => this.request("boxofficemojo-showdown", ...args);
    this["showdowns"] = (...args) => this.request("boxofficemojo-showdowns", ...args);
    this["title"] = (...args) => this.request("boxofficemojo-title", ...args);
    this["weekendDomestic"] = (...args) => this.request("boxofficemojo-weekend-domestic", ...args);
    this["weekendDomesticByDistributor"] = (...args) => this.request("boxofficemojo-weekend-domestic-by-distributor", ...args);
    this["weekendDomesticEstimates"] = (...args) => this.request("boxofficemojo-weekend-domestic-estimates", ...args);
    this["yearDomestic"] = (...args) => this.request("boxofficemojo-year-domestic", ...args);
    this["yearWorldwide"] = (...args) => this.request("boxofficemojo-year-worldwide", ...args);
  }
}

export { BoxOfficeMojoClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default BoxOfficeMojoClient;
