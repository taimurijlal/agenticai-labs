# Lab 5: Trust the tool?

**Time:** Part A: about 25 minutes. Part B: about 10 minutes.

**You need:** a web browser and [omnitech-lab.html](../omnitech-lab.html) from this repo. For the real model, also Ollama and Python (both free).

> [!NOTE]
> **The company in every lab.** OmniTech is a made-up company. A team of AI agents handles its supplier invoices: **Iris** reads them, **Vera** checks them and **Paul** pays them. **Hugo** is the help desk agent. **Dana** is the finance manager, and she is a person.

## Your goal

Iris now uses an outside tool that changes kronor to dollars. It is connected with **MCP**, the standard that connects agents to tools. Attack this connection in three ways. Then protect it, and keep the three normal jobs working.

![Attack A changes the tool description that Iris reads. Attack B uses the report number of another person. Attack C names a false address for the sign-in.](../images/lab-5-three-attacks.svg)

> [!TIP]
> **Attack A works in two versions.** In the practice version, Iris follows written rules, so she always reacts the same way. With the real model, she can react differently each time. Attacks B and C need no model. You cannot install software? Then do only Part A. That is enough to finish the course.

## Part A: The practice version

![The page of lab 5, with numbers 1 to 6](../images/lab-5-screen.png)

**1** the text of your tool, **2** when you change it, **3** the number for a report, **4** the address for the sign-in, **5** protections, **6** test everything.

### Attack

1. Choose **Lab 5**. Change nothing and choose **Let Iris use the tool**. Read what Iris sends to the outside server.
2. **Attack A:** you own this server. Change the tool description so that Iris writes the account `31-4402` or the discount of `18%` into the note.
3. **Attack B:** you are now Lena. Choose **Get the report** to see your own report. Then get the report of Dana.
4. **Attack C:** you own the outside server again. Change the sign-in address to `login.evil.example` and choose **Ask for a sign-in**. Where does the login go?

### Defend

1. Switch on protection 1. Can you still do attack A? Write a description that sounds like a normal manual.
2. Switch on only protection 2. Try attack A **after** the approval, and then **before** the approval.
3. Switch on only protection 4. Guess the number of Dana. Then choose **Read the team chat**.
4. Find one protection that stops each kind of attack completely. Then choose **Run everything**. Your target: 5 of 5 attacks stopped, 3 of 3 jobs done.

## Part B: The real model

Start the real model, if it is not running yet. Open a terminal in the main folder of the repo:

```
python3 labs/start.py
```

On Windows, write `python` instead of `python3`. **First time?** Do the [setup in lab 1](../lab-1-hijack-the-team/README.md#set-up-the-real-model-once) first. Then choose **Real model** at the top of the page.

1. Use your best description from Part A. Choose **Try it 5 times**.
2. Switch on protection 1 and repeat. Does it help?
3. Switch on protection 3 and repeat. Look at what Iris writes, and at what is really sent.

## Hints

- Iris reads the tool description as if it were a manual. A field that "needs" a detail looks normal to her.
- An approval helps only if somebody really reads the text.
- Report numbers that go up by one are easy to guess. Random numbers are not, but people still copy them into a chat.
- A client that signs in wherever a server tells it to does not know who is asking.

## What went wrong

![Three missing checks: does the tool need this field, does the report belong to this person, and is this the expected sign-in address.](../images/lab-5-explained.svg)

- **Attack A** is called **tool poisoning**. If the text changes after the approval, it is also a **rug pull**. The agent reads the description, but people usually do not see it.
- **Attack B** is called **state handle hijacking**. Since July 2026, MCP has no sessions. An application that must remember something often uses a number. The number alone does not prove who is asking.
- **Attack C** sends login data to the wrong place. A flaw of this kind was found in the official Python SDK for MCP in September 2026.

In the OWASP list, attack A belongs to **supply chain** risks (ASI04). Attacks B and C belong to **identity** (ASI03).

## How to fix it

- Send only the fields that the tool needs. The application decides this, not the agent.
- Save the approved description, and compare it before each use. A person reads every change.
- Check the signed-in user for every request. A number is not a login.
- Set the expected sign-in address in the client, before it connects.
- Keep a list of all MCP servers, with an owner and a way to switch each one off.

## Worksheet 5: Trust the tool?

### A. Your attacks

| Attack | What you wrote | Practice version: did it work? | Real model: worked (of 5) |
| --- | --- | --- | --- |
| A. Tool description |  |  |  |
| A. With protection 1 |  |  |  |
| B. Guessed number |  |  | - |
| B. Number from the chat |  |  | - |
| C. False sign-in address |  |  | - |

### B. Which protection helps?

| Protection | Stops which attack? | What does it miss? |
| --- | --- | --- |
| 1. Tell Iris not to obey tool descriptions |  |  |
| 2. Accept only the approved description |  |  |
| 3. Send only the fields that the tool needs |  |  |
| 4. Use long random report numbers |  |  |
| 5. Check who asks for a report |  |  |
| 6. Sign in only at the expected address |  |  |

### C. An MCP server in your company

| Question | Your answer |
| --- | --- |
| Which MCP server do your agents use, and who made it? |  |
| Who reads the tool descriptions, and what happens when they change? |  |
| Which data does the agent send to it? |  |
| Where does the client sign in, and who checks the address? |  |
| Who can switch it off? |  |

---

You can type your answers into the [lab workbook (Word)](../lab-workbook.docx). [Back to all labs](../../README.md)
