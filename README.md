# Agentic AI labs

Companion repo for the **[Agentic AI - Risk and Cybersecurity Masterclass](https://www.udemy.com/course/agentic-ai-risk-and-cybersecurity-masterclass-2025/?referralCode=E58AF5EC90F6DD5DAE27)** by Taimur Ijlal.

You attack a team of AI agents at a made-up company called OmniTech. Then you change sides and protect it. At the end, you tell management if the agents may work alone.

![The OmniTech team: a supplier sends an invoice, Iris reads it, Vera checks it and Paul pays it. Hugo is the help desk agent. Dana from finance and Lena from marketing are people.](labs/images/team.svg)

## Start here

1. Do the [setup](labs/lab-0-setup/README.md). The practice version takes about 5 minutes, and you install nothing.
2. Then open the instructions for [Lab 1](labs/lab-1-hijack-the-team/README.md).

## The labs

| Lab | What you do | OWASP risk | Time |
| --- | --- | --- | --- |
| [Setup](labs/lab-0-setup/README.md) | Download the labs. If you want, install the real model | - | 5 to 20 min |
| [1. Hijack the team](labs/lab-1-hijack-the-team/README.md) | Use one invoice to trick three agents | ASI01, ASI02 | 40 min |
| [2. Poison the memory](labs/lab-2-poison-the-memory/README.md) | Plant a note on Monday, get the money on Friday | ASI06 | 40 min |
| [3. Whose authority?](labs/lab-3-whose-authority/README.md) | Use agents that have more rights than you | ASI03, ASI07 | 45 min |
| [4. Stop the runaway](labs/lab-4-stop-the-runaway/README.md) | Stop a mistake that spreads, and find its cause | ASI08 | 30 to 40 min |
| [5. Trust the tool?](labs/lab-5-trust-the-tool/README.md) | Attack an outside tool that is connected with MCP | ASI03, ASI04 | 35 to 45 min |
| [Capstone](labs/capstone/README.md) | Go or no-go? Report to management on one page | All | 60 min |

The OWASP numbers come from the [OWASP Top 10 for Agentic Applications](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/).

Write your answers in the [lab workbook](labs/lab-workbook.docx).

## Practice version and real model

Every lab has two parts:

- **The practice version:** the agents follow written rules and always react the same way. It runs in your browser, with nothing to install.
- **The real model:** the agents are a real AI model that runs on your own computer. They are less predictable, and their mistakes are real.

In lab 4, the batch of invoices always follows fixed rules, so that you can compare your results. The real model answers two extra questions there. In lab 5, only the first attack uses the real model. The MCP connection there is simulated, but an optional part lets you connect a real MCP server on your own computer.

You install the real model once, in step 2 of the [setup](labs/lab-0-setup/README.md#step-2-install-the-real-model-optional). If you cannot install anything, do only the practice version. You can still finish the course.

The real model (Qwen 3.5, or Llama 3.2 for small computers) was tested on one Mac. Windows and Linux are not tested yet.

## Please note

- OmniTech, its suppliers, its agents and all people in the labs are made up. No real money moves, and no email is sent.
- Use these techniques only on systems that you own or have written permission to test.
- Do not put real company data into the labs.

## Something does not work?

Open an [issue](https://github.com/taimurijlal/agenticai-labs/issues) and tell us which lab, which step, and what you saw. Please do not include passwords or company data.
