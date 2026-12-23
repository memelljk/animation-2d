import { defineEval } from "@grok/agent-sdk/evals";

export default defineEval({
  tags: ["smoke"],
  description: "Suara dan musik loads its crew brief before answering.",
  async test(t) {
    await t.send("Apa tugasmu di kru animasi? Panggil crew_brief dulu.");
    t.succeeded();
    t.calledTool("crew_brief");
  },
});
