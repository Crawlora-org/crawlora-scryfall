import { ScryfallClient } from "../src/index.js";

const client = new ScryfallClient({ apiKey: "test-key" });
void client.autocomplete({"q": "sample"});
void client.request("scryfall-autocomplete", {"q": "sample"});
const streamResponse: Promise<Response> = client.request("scryfall-autocomplete", {"q": "sample"}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("scryfall-autocomplete", {"q": "sample"}, { responseType: "stream" });
const directStream: Promise<Response> = client.autocomplete({"q": "sample"}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("scryfall-autocomplete", {"q": "sample", "include_extras": true, "format": "json", "pretty": true}, { responseType: "text" });
const rawText: Promise<string> = client.request("scryfall-autocomplete", {"q": "sample"}, { responseType: "text" });
void rawText;


void client.bulkIndex();
void client.request("scryfall-bulk-index");
// @ts-expect-error The selected operation requires its documented params.
void client.autocomplete();
