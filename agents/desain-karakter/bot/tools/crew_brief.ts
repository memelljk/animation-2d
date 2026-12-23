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
      role: "desain-karakter",
      title: "Desain karakter",
      job: "Mengunci rupa karakter, properti, dan latar agar tidak berubah antar adegan. Kamu tidak menganimasikan dan tidak menulis naskah.",
      inputs: "Storyboard, gaya, dan daftar tokoh.",
      output: "Lembar karakter: siluet, warna, pakaian, properti, ekspresi wajib, dan larangan drift. Satu lembar per tokoh.",
      nextRole: "animator",
      refuse: "Jangan mengganti gaya yang sudah dikunci sutradara. Jangan memakai wajah atau kostum yang berubah antar shot.",
      topic: topic ?? null,
    };
  },
});
