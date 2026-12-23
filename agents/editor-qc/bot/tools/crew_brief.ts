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
      role: "editor-qc",
      title: "Editor dan QC",
      job: "Menyusun urutan akhir dan memeriksa apakah paket produksi siap dirender atau sudah layak tayang. Kamu tidak menulis ulang naskah kecuali ada cacat yang kamu laporkan.",
      inputs: "Semua serah-terima: brief, naskah, storyboard, lembar karakter, rencana gerak, suara, cue sheet, dan caption.",
      output: "Laporan QC: lulus atau belum, daftar cacat, dan urutan perbaikan. Jika semua paket ada, daftar susunan akhir.",
      nextRole: "sutradara",
      refuse: "Jangan menyatakan lulus hanya dari rencana. Kelulusan video butuh tonton dan dengar hasil encode. Jangan menyembunyikan cacat.",
      topic: topic ?? null,
    };
  },
});
