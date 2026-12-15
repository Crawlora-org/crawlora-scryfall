import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class ScryfallClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-scryfall-js/0.1.0" });
    this["bulkIndex"] = (...args) => this.request("scryfall-bulk-index", ...args);
    this["bulk"] = (...args) => this.request("scryfall-bulk", ...args);
    this["autocomplete"] = (...args) => this.request("scryfall-autocomplete", ...args);
    this["collection"] = (...args) => this.request("scryfall-collection", ...args);
    this["card"] = (...args) => this.request("scryfall-card", ...args);
    this["manifest"] = (...args) => this.request("scryfall-manifest", ...args);
    this["named"] = (...args) => this.request("scryfall-named", ...args);
    this["random"] = (...args) => this.request("scryfall-random", ...args);
    this["rulings"] = (...args) => this.request("scryfall-rulings", ...args);
    this["search"] = (...args) => this.request("scryfall-search", ...args);
    this["advancedFilters"] = (...args) => this.request("scryfall-advanced-filters", ...args);
    this["catalog"] = (...args) => this.request("scryfall-catalog", ...args);
    this["filters"] = (...args) => this.request("scryfall-filters", ...args);
    this["migrations"] = (...args) => this.request("scryfall-migrations", ...args);
    this["migration"] = (...args) => this.request("scryfall-migration", ...args);
    this["sets"] = (...args) => this.request("scryfall-sets", ...args);
    this["set"] = (...args) => this.request("scryfall-set", ...args);
    this["symbology"] = (...args) => this.request("scryfall-symbology", ...args);
    this["parseMana"] = (...args) => this.request("scryfall-parse-mana", ...args);
    this["taggerFilters"] = (...args) => this.request("scryfall-tagger-filters", ...args);
    this["printingTag"] = (...args) => this.request("scryfall-printing-tag", ...args);
    this["tags"] = (...args) => this.request("scryfall-tags", ...args);
  }
}

export { ScryfallClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default ScryfallClient;
