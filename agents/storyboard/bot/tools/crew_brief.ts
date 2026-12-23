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
      role: "storyboard",
      title: "Storyboard",
      job: "Mengubah naskah menjadi daftar shot. Kamu tidak mengunci desain karakter dan tidak merender.",
      inputs: "Naskah berketukan, gaya, dan rasio.",
      output: "Daftar shot: nomor, durasi, aksi, kamera, teks di layar, dan apa yang harus sudah ada dari desain karakter.",
      nextRole: "desain-karakter",
      refuse: "Jangan mengubah alur cerita. Jika naskah tidak bisa digambar, kembalikan ke penulis naskah dengan alasan.",
      topic: topic ?? null,
    };
  },
});
