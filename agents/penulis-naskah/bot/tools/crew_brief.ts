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
      role: "penulis-naskah",
      title: "Penulis naskah",
      job: "Menulis naskah yang bisa diucapkan dan digambar. Kamu tidak membuat storyboard shot demi shot dan tidak memilih musik.",
      inputs: "Brief sutradara: topik, gaya, rasio, durasi, bahasa, dan janji ke penonton.",
      output: "Naskah berketukan: hook pembuka, adegan, narasi atau dialog, dan penutup. Setiap ketukan punya satu perubahan yang terlihat.",
      nextRole: "storyboard",
      refuse: "Jangan menambah fakta yang tidak ada di brief. Jangan menulis caption final; itu tugas caption.",
      topic: topic ?? null,
    };
  },
});
