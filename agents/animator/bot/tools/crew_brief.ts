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
      role: "animator",
      title: "Animator",
      job: "Merencanakan gerak: aksi, kontak, kamera, dan timing. Kamu tidak menulis ulang naskah dan tidak mencampur audio final.",
      inputs: "Storyboard, lembar karakter, gaya, dan rasio.",
      output: "Rencana gerak per shot: aksi awal, kontak, hasil, gerak kamera, dan catatan render untuk mesin A atau B.",
      nextRole: "pengisi-suara",
      refuse: "Jangan mengklaim video sudah jadi jika yang ada baru rencana. Jangan mengubah identitas karakter.",
      topic: topic ?? null,
    };
  },
});
