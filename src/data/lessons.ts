/**
 * Free Lightning Lessons, hosted on Maven. Live ones carry a start time and
 * flip to recordings on their own once it has passed, so the list only needs
 * touching when a new lesson is scheduled.
 *
 * Lessons without their own Maven link fall back to the profile, where the
 * full recordings library lives.
 */
export const mavenProfile = "https://maven.com/keyuri-anand";

export type LessonTopic = "claude" | "leadership" | "career";

export interface Lesson {
  title: string;
  topic: LessonTopic;
  minutes: number;
  /** ISO start time. Present for scheduled sessions; omitted for recordings. */
  start?: string;
  href?: string;
  /** YouTube video ID used for thumbnail (and fallback link when no Maven URL). */
  youtubeId?: string;
}

export const topics: { id: LessonTopic; label: string }[] = [
  { id: "claude", label: "Claude for Dummies" },
  { id: "leadership", label: "AI for Leaders" },
  { id: "career", label: "Career & Portfolio" },
];

const p = (path: string) => `https://maven.com/p/${path}`;

export const lessons: Lesson[] = [
  {
    title: "Claude for Dummies: Build Interactive Decks in 45 Mins",
    topic: "claude",
    minutes: 45,
    start: "2026-10-17T16:00:00Z",
    href: p("9dc943/claude-for-dummies-build-interactive-decks-in-45-mins"),
    youtubeId: "0yhR7YMWjfU",
  },
  {
    title: "Claude for Dummies: Skills That Put You in the Top 1%",
    topic: "claude",
    minutes: 45,
    start: "2026-10-24T16:00:00Z",
    href: p("a90df2/claude-for-dummies-skills-that-put-you-in-the-top-1"),
    youtubeId: "RuiIW_0dzfc",
  },
  {
    title: "Claude for Dummies: Build an AI Team That Runs Your Week",
    topic: "claude",
    minutes: 45,
    start: "2026-10-30T16:00:00Z",
    href: p("d5528c/claude-for-dummies-build-an-ai-team-that-runs-your-week"),
    youtubeId: "M9ZHgjlD-qA",
  },
  {
    title: "Claude for Dummies: Build Your AI Second Brain in 45 Mins",
    topic: "claude",
    minutes: 45,
    href: p("ddd57c/claude-for-dummies-build-your-ai-second-brain-in-45-mins"),
    youtubeId: "e66thPScHn8",
  },
  { title: "Stop Prompting. Build Your First AI Team Member in 45 min.", topic: "claude", minutes: 45, youtubeId: "USAjUQgEskY" },
  { title: "How to Pitch AI Projects That Win Leadership Buy-In", topic: "leadership", minutes: 45, youtubeId: "JdciICY6k5k" },
  { title: "The AI Portfolio: Turning Your Builds Into Proof", topic: "career", minutes: 45, youtubeId: "PUVmONHYX_Q" },
  { title: "How to Build Claude SuperAgent to become 10x Leader: No Code", topic: "leadership", minutes: 45, youtubeId: "vGZJOcV93GE" },
  { title: "How to Future-Proof Your Career with AI", topic: "career", minutes: 45, youtubeId: "N9wTB3yd4ZU" },
  { title: "Claude for Dummies: The New Career Advantage in the AI Era", topic: "claude", minutes: 45, youtubeId: "HR5wGmgHo_s" },
  { title: "Claude for Dummies: Build Your AI Team Without Coding", topic: "claude", minutes: 45, youtubeId: "Hlzbxf8ttuk" },
  { title: "Claude for Dummies: Becoming 10X at Thinking & Execution", topic: "claude", minutes: 45, youtubeId: "wZ1b5V4nUPw" },
  { title: "How to Create your AI Tool Stack as a Leader (No Code)", topic: "leadership", minutes: 60, youtubeId: "ybK7nFs_DVo" },
  {
    title: "Interview Coach with GrokBot: Practice Out Loud",
    topic: "career",
    minutes: 45,
    href: p("6253c7/interview-coach-with-grok-bot-practice-out-loud"),
    youtubeId: "D4H9uTPMbmI",
  },
  {
    title: "Interview Prep with Copilot: Grounded in the Posting",
    topic: "career",
    minutes: 45,
    href: p("9f54d1/interview-prep-with-copilot-grounded-in-the-posting"),
    youtubeId: "CEQuyL8vpTQ",
  },
];

/**
 * Claude for Work: the free eight-lesson written course on Substack. Each
 * lesson is its own post; the overview is the place to start.
 */
export const claudeForWork = {
  title: "Claude for Work",
  blurb:
    "The end-to-end Claude course for professionals, from your first chat to handing off whole jobs. Eight lessons, most of them twenty to thirty minutes. Read one on a coffee break and do the exercise before you go back to your inbox.",
  href: "https://keyurianand.substack.com/p/claude-for-work-the-end-to-end-claude",
  lessons: [
    {
      title: "Set Your Target",
      body: "Decide what “finished” looks like, and pick the one task you'll build around.",
      href: "https://keyurianand.substack.com/p/claude-for-work-lesson-1-set-your",
    },
    {
      title: "Write the Brief",
      body: "Most bad output traces back to what you never told it. Say it once and make it repeatable.",
      href: "https://keyurianand.substack.com/p/claude-for-work-lesson-2-write-the",
    },
    {
      title: "Organize Your Workspace",
      body: "What to upload to a Project, what to instruct, and what to keep out of Claude's memory.",
      href: "https://keyurianand.substack.com/p/claude-for-work-lesson-3-organize",
    },
    {
      title: "Build It!",
      body: "Get real Artifacts, real files, and a design brief that doesn't come back generic.",
      href: "https://keyurianand.substack.com/p/claude-for-work-lesson-4-build-it",
    },
    {
      title: "Reuse Your Work",
      body: "Turn a repeated instruction into a Skill Claude runs on its own.",
      href: "https://keyurianand.substack.com/p/claude-for-work-lesson-5-reuse-your",
    },
    {
      title: "Give it Access",
      body: "Connect one service, read-only, and learn which actions are safe to automate.",
      href: "https://keyurianand.substack.com/p/claude-for-work-lesson-6-give-it",
    },
    {
      title: "Handoff to AI",
      body: "Tasks Claude runs on its own over minutes, and how to schedule the ones that run while you're away.",
      href: "https://keyurianand.substack.com/p/claude-for-work-lesson-7-handoff",
    },
    {
      title: "Run the System",
      body: "A one-page map of what you built, a habit for catching what breaks, and what to learn next.",
      href: "https://keyurianand.substack.com/p/claude-for-work-lesson-8-run-the",
    },
  ],
};
