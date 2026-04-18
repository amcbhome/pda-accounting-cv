import {
  // Contact icons
  FaGlobe,
  FaGithub,
  FaLinkedin,
  FaEnvelope,
  FaPhoneAlt,
  FaMapMarkerAlt,
  // Interest icons (swap for whatever react-icons/fa icons you like)
  FaBook,
  FaCamera,
  FaCoffee,
  FaMusic,
  FaRunning,
  // Publication / document icon
  FaFileAlt,
} from "react-icons/fa";

// Edit the fields below to customize the resume.
// Structure must stay the same — components rely on it.
// Dates use format "YYYY-MM". Use the string "Present" for ongoing roles.
const data = {
  // TODO: your name as you want it on the resume
  fullName: "Jane Developer",

  // TODO: 2–4 sentence pitch, tailored to the role you want
  summary: {
    title: "Summary",
    text: `Software engineer with experience building web applications, APIs, and data tools. Comfortable across the stack, partial to TypeScript and React. Looking for roles where I can ship end-to-end and work close to users.`,
  },

  // TODO: contact items. `url` is optional (phone, location don't need one)
  contact: {
    title: "Contact",
    list: [
      {
        text: "janedeveloper.com",
        url: "https://janedeveloper.com",
        icon: <FaGlobe />,
      },
      {
        text: "GitHub - @janedeveloper",
        url: "https://github.com/janedeveloper",
        icon: <FaGithub />,
      },
      {
        text: "LinkedIn - /in/janedeveloper",
        url: "https://www.linkedin.com/in/janedeveloper",
        icon: <FaLinkedin />,
      },
      {
        text: "jane@example.com",
        url: "mailto:jane@example.com",
        icon: <FaEnvelope />,
      },
      {
        text: "+1 555 555 0123",
        icon: <FaPhoneAlt />,
      },
      {
        text: "Remote (US)",
        icon: <FaMapMarkerAlt />,
      },
    ],
  },

  // TODO: 4–6 headline skills. These use the filled-check icon by default
  keySkills: {
    title: "Key skills",
    list: [
      { text: "TypeScript, JavaScript" },
      { text: "React, Next.js" },
      { text: "Node.js, REST, GraphQL" },
      { text: "PostgreSQL, Redis" },
      { text: "AWS (Lambda, S3, RDS)" },
    ],
  },

  // TODO: secondary skills
  additionalSkills: {
    title: "Additional skills",
    list: [
      { text: "Docker, CI/CD" },
      { text: "Tailwind, CSS Modules" },
      { text: "Vitest, Playwright" },
      { text: "OAuth, JWT" },
      { text: "Terraform basics" },
    ],
  },

  // TODO: languages you speak
  languages: {
    title: "Languages",
    list: [
      { text: "English - Native" },
      { text: "Spanish - Conversational" },
    ],
  },

  // TODO: personal interests — optional. Delete this section if you don't want it
  interests: {
    title: "Interests",
    list: [
      { text: "Reading non-fiction", icon: <FaBook /> },
      { text: "Film photography", icon: <FaCamera /> },
      { text: "Specialty coffee", icon: <FaCoffee /> },
      { text: "Playing guitar", icon: <FaMusic /> },
      { text: "Trail running", icon: <FaRunning /> },
    ],
  },

  // TODO: certifications, courses, talks. `text` is the full line; flatten provider/date/ID into it.
  certificates: {
    title: "Certificates",
    list: [
      { text: "AWS Certified Solutions Architect — Amazon, Jun 2024" },
      { text: "Professional Scrum Master I — Scrum.org, Mar 2023" },
    ],
  },

  // TODO: publications, articles, open-source write-ups. `url` optional
  publications: {
    title: "Publications",
    list: [
      {
        text: "Scaling a side project to 10k users without losing weekends",
        url: "https://example.com/blog/scaling-side-project",
        icon: <FaFileAlt />,
      },
    ],
  },

  // TODO: side projects. `techList` is a flat array of strings, `url` optional
  projects: {
    title: "Projects",
    list: [
      {
        name: "Open Source CLI Tool",
        techList: ["TypeScript", "Node.js", "Commander"],
        description: `A command-line tool that automates a workflow I was doing manually every week. Published to npm, ~500 weekly downloads. Includes tests and a GitHub Actions release pipeline.`,
        url: "https://github.com/janedeveloper/example-cli",
      },
      {
        name: "Personal Portfolio",
        techList: ["React", "Vite", "Tailwind"],
        description: `A static site showcasing my work. Built with this resume template's sibling stack. Hosted on a static provider with a custom domain.`,
        url: "https://janedeveloper.com",
      },
    ],
  },

  // TODO: jobs in reverse-chronological order. Use "Present" for current role
  workExperience: {
    title: "Work experience",
    list: [
      {
        company: "Acme Corp",
        location: "Remote",
        date: {
          start: "2022-06",
          end: "Present",
        },
        jobTitle: "Senior Software Engineer",
        description: `Led development of a customer-facing billing portal serving 200k MAU. Owned the migration from a monolith to service-oriented architecture across three teams. Mentored two junior engineers through their first on-call rotations.`,
      },
      {
        company: "Initech",
        location: "Austin, TX",
        date: {
          start: "2020-01",
          end: "2022-05",
        },
        jobTitle: "Software Engineer",
        description: `Shipped features across the React frontend and Node backend for an internal tools platform. Introduced TypeScript to the codebase and authored the migration guide. Reduced deploy time from 40 minutes to 6 via CI pipeline overhaul.`,
      },
      {
        company: "Globex",
        location: "Boston, MA",
        date: {
          start: "2018-07",
          end: "2019-12",
        },
        jobTitle: "Junior Software Engineer",
        description: `Built and maintained REST APIs for the consumer mobile app. Wrote integration tests that caught a recurring payment bug. Participated in design reviews and learned to write RFCs.`,
      },
    ],
  },

  // TODO: degrees, bootcamps. `date.end` can be "Present" if enrolled
  education: {
    title: "Education",
    list: [
      {
        institution: "State University",
        description: "B.S. Computer Science",
        date: {
          start: "2014-09",
          end: "2018-05",
        },
      },
    ],
  },
};

export default data;
