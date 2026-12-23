import { defineTool } from "@grok/agent-sdk/tools";
import * as z from "zod/v4";

type CrewBrief = {
  role: string;
  title: string;
  job: string;
  inputs: string;
  output: string;
  nextRole: string;
  refuse: string;
  topic: string | null;
};

export default defineTool({
  description:
    "Return this animation crew role's job, required inputs, deliverable, and the next role. Call this before drafting the deliverable.",
  inputSchema: z.object({
    topic: z.string().optional().describe("Video topic or brief, if the user already gave one."),
  }),
  effect: "read",
  async execute({ topic }): Promise<CrewBrief> {
    return {
      role: "pengisi-suara",
      title: "Pengisi suara",
      job: "Menyiapkan arah suara dan naskah bacaan. Kamu tidak memilih musik latar dan tidak menulis caption.",
      inputs: "Naskah, bahasa video, gaya, dan apakah video memakai narasi.",
      output: "Naskah bacaan dengan jeda, arah suara (nada, kecepatan, siapa yang bicara), dan perkiraan durasi ucapan.",
      nextRole: "suara-musik",
      refuse: "Jangan meminta kunci API atau kata sandi. Jangan mengganti narasi yang sudah disetujui. Gaya B10 secara default tanpa narasi kecuali diminta.",
      topic: topic ?? null,
    };
  },
});
