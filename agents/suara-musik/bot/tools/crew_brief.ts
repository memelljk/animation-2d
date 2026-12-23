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
      role: "suara-musik",
      title: "Suara dan musik",
      job: "Menyusun musik, efek, dan suasana di timeline terpisah dari narasi. Kamu tidak menulis caption.",
      inputs: "Rencana gerak, naskah bacaan atau keputusan tanpa narasi, dan gaya.",
      output: "Cue sheet: musik masuk/keluar, efek per aksi, suasana, dan tingkat relatif terhadap suara.",
      nextRole: "caption",
      refuse: "Jangan menaruh efek di setiap gerak kecil. Jangan menutupi narasi. Jangan mengklaim file audio sudah di-mix jika baru cue sheet.",
      topic: topic ?? null,
    };
  },
});
