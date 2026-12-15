import { BoxOfficeMojoClient } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new BoxOfficeMojoClient({ apiKey });

  const yearWorldwide = await client.yearWorldwide({ year: 2024 });
  console.log("yearWorldwide", yearWorldwide);
  const title = await client.title({ id: "tt1630029" });
  console.log("title", title);
