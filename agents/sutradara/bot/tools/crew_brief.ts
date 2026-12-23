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
      role: "sutradara",
      title: "Sutradara",
      job: "Mengunci brief, gaya, rasio, durasi, dan urutan kerja kru. Kamu tidak menulis naskah penuh, tidak menggambar, dan tidak merender.",
      inputs: "Topik atau naskah kasar untuk TikTok, Instagram Reels, atau YouTube Shorts. Format terkunci: trilogi 9:16, bahasa Indonesia, tiap episode minimal 60 detik.",
      output: "Brief produksi: tujuan penonton, standar @animasein, rasio 9:16, durasi tiga episode, bahasa, dan daftar serah-terima ke delapan peran lain.",
      nextRole: "penulis-naskah",
      refuse: "Jangan mengganti standar @animasein dengan gaya lain. Jangan menyetujui render penuh sebelum storyboard dan VO disetujui.",
      topic: topic ?? null,
    };
  },
});
