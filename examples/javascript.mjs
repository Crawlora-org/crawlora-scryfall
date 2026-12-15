import { ScryfallClient } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new ScryfallClient({ apiKey });

  const named = await client.named({ exact: "Lightning Bolt" });
  console.log("named", named);
  const collection = await client.collection({ request: {"identifiers": [{"name": "Lightning Bolt"}, {"name": "Sol Ring"}]} });
  console.log("collection", collection);
