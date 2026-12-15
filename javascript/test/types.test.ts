import { BoxOfficeMojoClient } from "../src/index.js";

const client = new BoxOfficeMojoClient({ apiKey: "test-key" });
void client.calendar({"year": 1, "month": 1});
void client.request("boxofficemojo-calendar", {"year": 1, "month": 1});
const streamResponse: Promise<Response> = client.request("boxofficemojo-calendar", {"year": 1, "month": 1}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("boxofficemojo-calendar", {"year": 1, "month": 1}, { responseType: "stream" });
const directStream: Promise<Response> = client.calendar({"year": 1, "month": 1}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("boxofficemojo-calendar", {"year": 1, "month": 1}, { responseType: "text" });
const rawText: Promise<string> = client.request("boxofficemojo-calendar", {"year": 1, "month": 1}, { responseType: "text" });
void rawText;


void client.brand();
void client.request("boxofficemojo-brand");
// @ts-expect-error The selected operation requires its documented params.
void client.calendar();
