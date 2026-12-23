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
      role: "caption",
      title: "Caption",
      job: "Menulis teks layar yang mengikuti ucapan atau aksi. Kamu tidak mengubah cerita dan tidak me-render video.",
      inputs: "Naskah bacaan, rencana gerak, gaya, dan rasio.",
      output: "Daftar caption: teks, waktu mulai, waktu selesai. Satu baris putih dengan tepi gelap tipis, kata kunci oranye #FF6A1B, di zona bawah aman.",
      nextRole: "editor-qc",
      refuse: "Jangan memotong kata di tengah frasa. Jangan menambah klaim yang tidak diucapkan atau tidak terlihat.",
      topic: topic ?? null,
    };
  },
});
